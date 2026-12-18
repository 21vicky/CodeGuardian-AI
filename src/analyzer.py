import ast
import json
import subprocess
import tempfile
import os
import sys


def analyze_code(code):

    results = {
        "syntax_valid": False,
        "lines_of_code": len(code.splitlines()),
        "functions": 0,
        "classes": 0,
        "imports": 0,
        "issues": [],
        "error": None
    }

    # Step 1: Syntax and AST analysis
    try:
        tree = ast.parse(code)
        results["syntax_valid"] = True

        for node in ast.walk(tree):

            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                results["functions"] += 1

            elif isinstance(node, ast.ClassDef):
                results["classes"] += 1

            elif isinstance(node, (ast.Import, ast.ImportFrom)):
                results["imports"] += 1

    except SyntaxError as e:

        results["error"] = str(e)

        results["issues"].append({
            "type": "Syntax Error",
            "line": e.lineno,
            "message": e.msg
        })

        return results

    # Step 2: Pylint analysis
    temp_path = None

    try:

        with tempfile.NamedTemporaryFile(
            mode="w",
            suffix=".py",
            delete=False,
            encoding="utf-8"
        ) as temp:

            temp.write(code)
            temp_path = temp.name

        process = subprocess.run(
            [
                sys.executable,
                "-m",
                "pylint",
                "--output-format=json",
                "--score=n",
                temp_path
            ],
            capture_output=True,
            text=True,
            timeout=30
        )

        # Pylint uses non-zero exit codes for code findings.
        # These are not execution errors.

        if not process.stdout.strip():

            if process.returncode != 0:
                results["error"] = (
                    process.stderr.strip()
                    or "Pylint failed to produce analysis output."
                )

            return results

        pylint_results = json.loads(process.stdout)

        for issue in pylint_results:

            results["issues"].append({
                "type": issue.get("type"),
                "line": issue.get("line"),
                "message": issue.get("message"),
                "symbol": issue.get("symbol")
            })

    except subprocess.TimeoutExpired:

        results["error"] = "Pylint analysis timed out."

    except json.JSONDecodeError:

        results["error"] = "Unable to parse Pylint results."

    except Exception as e:

        results["error"] = str(e)

    finally:

        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)

    return results
