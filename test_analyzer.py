from src.analyzer import analyze_code

sample_code = """
import os

def calculate(a, b):
    result = a + b
    return result

class Calculator:
    pass
"""

result = analyze_code(sample_code)

print("\n========== CODEGUARDIAN AI ==========")

for key, value in result.items():
    print(f"{key}: {value}")

print("\n=====================================")