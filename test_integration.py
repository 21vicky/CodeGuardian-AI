from src.analyzer import analyze_code
from src.security import scan_security
from src.optimizer import optimize_code


# Test 1: Clean Python code
clean_code = """
def add_numbers(a, b):
    return a + b
"""

# Test 2: Vulnerable Python code
vulnerable_code = """
import pickle

password = "admin123"

def execute(user_input):
    eval(user_input)

def load_data(data):
    return pickle.loads(data)
"""

# Test 3: Optimization opportunities
optimization_code = """
def calculate(numbers):
    result = []

    for i in range(len(numbers)):
        print(numbers[i])
        result.append(numbers[i] * 2)

    return result
"""


def run_test(name, code):

    print(f"\n========== {name} ==========")

    analysis = analyze_code(code)
    security = scan_security(code)
    optimization = optimize_code(code)

    print("Syntax Valid:", analysis["syntax_valid"])
    print("Code Issues:", len(analysis["issues"]))
    print("Security Issues:", security["total_issues"])
    print("Optimization Suggestions:", optimization["total_suggestions"])

    assert analysis["syntax_valid"] is True
    assert analysis["error"] is None
    assert security["error"] is None
    assert optimization["error"] is None

    print("TEST PASSED ✅")


if __name__ == "__main__":

    run_test("CLEAN CODE TEST", clean_code)

    run_test("SECURITY TEST", vulnerable_code)

    run_test("OPTIMIZATION TEST", optimization_code)

    print("\n================================")
    print("ALL INTEGRATION TESTS PASSED!")
    print("================================")
