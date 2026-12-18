import subprocess
import tempfile
import json
import os
import sys


def scan_security(code):

    results = {
        "total_issues": 0,
        "high": 0,
        "medium": 0,
        "low": 0,
        "issues": [],
        "error": None
    }

    temp_path = None

    try:
        # Create temporary Python file
        with tempfile.NamedTemporaryFile(
            mode="w",
            suffix=".py",
            delete=False,
            encoding="utf-8"
        ) as temp:

            temp.write(code)
            temp_path = temp.name

        # Run Bandit
        process = subprocess.run(
            [
                sys.executable,
                "-m",
                "bandit",
                "-f",
                "json",
                "-q",
                temp_path
            ],
            capture_output=True,
            text=True,
            timeout=30
        )

        # Parse JSON results
        if not process.stdout.strip():
            results["error"] = process.stderr.strip() or "No Bandit output."
            return results

        report = json.loads(process.stdout)

        metrics = report.get("metrics", {}).get("_totals", {})

        results["total_issues"] = metrics.get("SEVERITY.HIGH", 0) + \
                                  metrics.get("SEVERITY.MEDIUM", 0) + \
                                  metrics.get("SEVERITY.LOW", 0)

        results["high"] = metrics.get("SEVERITY.HIGH", 0)
        results["medium"] = metrics.get("SEVERITY.MEDIUM", 0)
        results["low"] = metrics.get("SEVERITY.LOW", 0)

        for issue in report.get("results", []):

            results["issues"].append({
                "severity": issue.get("issue_severity"),
                "confidence": issue.get("issue_confidence"),
                "line": issue.get("line_number"),
                "test_name": issue.get("test_name"),
                "message": issue.get("issue_text")
            })

    except subprocess.TimeoutExpired:
        results["error"] = "Security scan timed out."

    except json.JSONDecodeError:
        results["error"] = "Unable to parse Bandit JSON output."

    except Exception as e:
        results["error"] = str(e)

    finally:
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)

    return results
