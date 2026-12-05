"""
Isolated Python/SymPy/Pint Verification Sandbox for the Neutral Judge.

Validates candidate verification scripts using:
1. Static AST inspection (blocks unsafe imports, file I/O, network, exec/eval).
2. Anti-faking checks (flags print-only scripts or swallowed AssertionErrors).
3. Subprocess execution with strict timeout and restricted environment.
4. Optional hidden benchmark ground-truth assertions.

Outputs a JSON dict conforming to `#/$defs/sandboxOutcome` in
`schemas/judge_verdict.schema.json`.
"""

from __future__ import annotations

import ast
import json
import os
import subprocess
import sys
import tempfile
from dataclasses import asdict, dataclass
from typing import Any, Dict, List, Optional, Tuple

ALLOWED_MODULES = frozenset({
    "math",
    "cmath",
    "statistics",
    "fractions",
    "decimal",
    "itertools",
    "functools",
    "typing",
    "numpy",
    "scipy",
    "sympy",
    "pint",
})

BANNED_CALLS = frozenset({
    "eval",
    "exec",
    "compile",
    "open",
    "__import__",
    "input",
    "breakpoint",
    "globals",
    "locals",
    "vars",
    "getattr",
    "setattr",
    "delattr",
})

BANNED_ATTRIBUTES = frozenset({
    "__subclasses__",
    "__bases__",
    "__globals__",
    "__builtins__",
    "__code__",
    "__closure__",
    "system",
    "popen",
})

@dataclass
class SandboxOutcome:
    executed: bool
    exit_code: int
    dimensional_check_passed: bool
    bounds_check_passed: bool
    stdout_summary: str

def inspect_ast(code: str) -> Tuple[bool, List[str], Dict[str, bool]]:
    """
    Statically inspects candidate Python code for safety and anti-faking heuristics.

    Returns:
        (is_safe, violations, heuristics)
    """
    violations: List[str] = []
    heuristics = {
        "has_computation": False,
        "uses_dimensional_tool_or_assert": False,
        "swallows_assertion_error": False,
    }

    if not code or not code.strip():
        return False, ["Empty verification code provided."], heuristics

    try:
        tree = ast.parse(code)
    except SyntaxError as exc:
        return False, [f"SyntaxError at line {exc.lineno}: {exc.msg}"], heuristics

    for node in ast.walk(tree):
        # 1. Import allowlist enforcement
        if isinstance(node, ast.Import):
            for alias in node.names:
                root_pkg = alias.name.split(".")[0]
                if root_pkg not in ALLOWED_MODULES:
                    violations.append(f"Disallowed import: '{alias.name}'")
                if root_pkg in {"pint", "sympy"}:
                    heuristics["uses_dimensional_tool_or_assert"] = True

        elif isinstance(node, ast.ImportFrom):
            if node.module is None:
                violations.append("Relative imports are disallowed.")
            else:
                root_pkg = node.module.split(".")[0]
                if root_pkg not in ALLOWED_MODULES:
                    violations.append(f"Disallowed import from: '{node.module}'")
                if root_pkg in {"pint", "sympy"}:
                    heuristics["uses_dimensional_tool_or_assert"] = True

        # 2. Dangerous builtin calls
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in BANNED_CALLS:
                violations.append(f"Disallowed call: '{node.func.id}()'")

        # 3. Dangerous dunder / attribute access
        elif isinstance(node, ast.Attribute):
            if node.attr in BANNED_ATTRIBUTES:
                violations.append(f"Disallowed attribute access: '.{node.attr}'")

        # 4. Detect genuine computation vs. print-only faking
        elif isinstance(node, (ast.BinOp, ast.UnaryOp, ast.AugAssign)):
            heuristics["has_computation"] = True

        elif isinstance(node, ast.Assert):
            heuristics["uses_dimensional_tool_or_assert"] = True

        # 5. Detect exception swallowing around assertions
        elif isinstance(node, ast.ExceptHandler):
            if node.type is None:
                # Bare `except:` with only pass/print is suspicious
                if all(isinstance(stmt, (ast.Pass, ast.Expr)) for stmt in node.body):
                    heuristics["swallows_assertion_error"] = True
            elif isinstance(node.type, ast.Name) and node.type.id in {"AssertionError", "Exception", "BaseException"}:
                if all(isinstance(stmt, (ast.Pass, ast.Expr)) for stmt in node.body):
                    heuristics["swallows_assertion_error"] = True

    is_safe = len(violations) == 0
    return is_safe, violations, heuristics

def _build_runner_script(candidate_code: str, benchmark_assertions: Optional[str]) -> str:
    """Wraps candidate code with optional resource limits and hidden benchmark assertions."""
    preamble = (
        "import math\n"
        "try:\n"
        "    import resource\n"
        "    resource.setrlimit(resource.RLIMIT_CPU, (12, 12))\n"
        "    resource.setrlimit(resource.RLIMIT_AS, (1024 * 1024 * 1024, 1024 * 1024 * 1024))\n"
        "except Exception:\n"
        "    pass\n\n"
    )
    marker = "\nprint('__SANDBOX_CANDIDATE_OK__')\n"
    postamble = ""
    if benchmark_assertions and benchmark_assertions.strip():
        postamble = (
            "\n# --- Hidden Benchmark Bounds Assertions ---\n"
            f"{benchmark_assertions}\n"
            "print('__SANDBOX_BOUNDS_OK__')\n"
        )
    else:
        postamble = "\nprint('__SANDBOX_BOUNDS_SKIPPED__')\n"

    return preamble + candidate_code + marker + postamble

def verify_code(
    candidate_code: str,
    benchmark_assertions: Optional[str] = None,
    timeout_seconds: int = 15,
    require_computation: bool = True,
) -> Dict[str, Any]:
    """
    Executes candidate Python verification code in an isolated subprocess and
    returns a dict matching `#/$defs/sandboxOutcome` in `judge_verdict.schema.json`.
    """
    is_safe, violations, heuristics = inspect_ast(candidate_code)

    if not is_safe:
        return asdict(
            SandboxOutcome(
                executed=False,
                exit_code=-1,
                dimensional_check_passed=False,
                bounds_check_passed=False,
                stdout_summary="AST_REJECTED: " + "; ".join(violations),
            )
        )

    if heuristics["swallows_assertion_error"]:
        return asdict(
            SandboxOutcome(
                executed=False,
                exit_code=-2,
                dimensional_check_passed=False,
                bounds_check_passed=False,
                stdout_summary="ANTI_FAKE_FLAG: Code swallows AssertionError/Exception silently.",
            )
        )

    if require_computation and not heuristics["has_computation"]:
        return asdict(
            SandboxOutcome(
                executed=False,
                exit_code=-3,
                dimensional_check_passed=False,
                bounds_check_passed=False,
                stdout_summary="ANTI_FAKE_FLAG: No arithmetic or symbolic operations detected (print-only script).",
            )
        )

    wrapped_script = _build_runner_script(candidate_code, benchmark_assertions)

    with tempfile.NamedTemporaryFile(
        mode="w", suffix=".py", encoding="utf-8", delete=False
    ) as tmp:
        tmp.write(wrapped_script)
        tmp_path = tmp.name

    try:
        # Clean environment: no API keys or proxy secrets, while preserving OS runtime DLL paths
        clean_env = {
            "PATH": os.environ.get("PATH", ""),
            "PYTHONNOUSERSITE": "1",
            "PYTHONDONTWRITEBYTECODE": "1",
        }
        if os.name == "nt":
            for win_var in ("SYSTEMROOT", "WINDIR", "TEMP", "TMP", "PATHEXT"):
                if win_var in os.environ:
                    clean_env[win_var] = os.environ[win_var]
        proc = subprocess.run(
            [sys.executable, "-I", tmp_path],
            capture_output=True,
            text=True,
            timeout=timeout_seconds,
            env=clean_env,
        )

        stdout = proc.stdout.strip()
        stderr = proc.stderr.strip()
        candidate_ok = "__SANDBOX_CANDIDATE_OK__" in stdout
        bounds_ok = (
            "__SANDBOX_BOUNDS_OK__" in stdout
            or "__SANDBOX_BOUNDS_SKIPPED__" in stdout
        )

        # Pint DimensionalityError or AssertionError signals dimensional failure
        dim_error = (
            "DimensionalityError" in stderr
            or "UndefinedUnitError" in stderr
            or (not candidate_ok and "AssertionError" in stderr)
        )
        dim_passed = (
            proc.returncode == 0
            and candidate_ok
            and not dim_error
            and heuristics["uses_dimensional_tool_or_assert"]
        )

        cleaned_stdout = (
            stdout.replace("__SANDBOX_CANDIDATE_OK__", "")
            .replace("__SANDBOX_BOUNDS_OK__", "")
            .replace("__SANDBOX_BOUNDS_SKIPPED__", "")
            .strip()
        )
        summary_parts = []
        if cleaned_stdout:
            summary_parts.append(f"STDOUT:\n{cleaned_stdout[:1500]}")
        if stderr:
            summary_parts.append(f"STDERR:\n{stderr[:1000]}")
        if not heuristics["uses_dimensional_tool_or_assert"]:
            summary_parts.append(
                "NOTE: No explicit Pint/SymPy unit check or assert statement detected."
            )

        return asdict(
            SandboxOutcome(
                executed=True,
                exit_code=proc.returncode,
                dimensional_check_passed=dim_passed,
                bounds_check_passed=(proc.returncode == 0 and bounds_ok),
                stdout_summary="\n".join(summary_parts) or "Executed cleanly with no output.",
            )
        )

    except subprocess.TimeoutExpired:
        return asdict(
            SandboxOutcome(
                executed=True,
                exit_code=124,
                dimensional_check_passed=False,
                bounds_check_passed=False,
                stdout_summary=f"TIMEOUT: Execution exceeded {timeout_seconds}s limit.",
            )
        )
    finally:
        if os.path.exists(tmp_path):
            os.remove(tmp_path)

if __name__ == "__main__":
    # CLI usage: python judge/verifier_sandbox.py <script.py> [assertions.py]
    if len(sys.argv) < 2:
        print("Usage: python judge/verifier_sandbox.py <candidate_script.py> [assertions.py]")
        sys.exit(1)

    with open(sys.argv[1], "r", encoding="utf-8") as f:
        code_text = f.read()

    assertions_text = None
    if len(sys.argv) >= 3:
        with open(sys.argv[2], "r", encoding="utf-8") as f:
            assertions_text = f.read()

    result = verify_code(code_text, benchmark_assertions=assertions_text)
    print(json.dumps(result, indent=2))
