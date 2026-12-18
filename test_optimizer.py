from src.optimizer import optimize_code

sample_code = """
def calculate_numbers(numbers):

    result = []

    for i in range(len(numbers)):
        print(numbers[i])
        result.append(numbers[i] * 2)

    return result
"""

result = optimize_code(sample_code)

print("\n========== CODEGUARDIAN OPTIMIZER ==========")

print("Total Suggestions:", result["total_suggestions"])

for suggestion in result["suggestions"]:

    print("\nCategory:", suggestion["category"])
    print("Line:", suggestion["line"])
    print("Issue:", suggestion["issue"])
    print("Suggestion:", suggestion["suggestion"])

print("\nError:", result["error"])

print("\n============================================")