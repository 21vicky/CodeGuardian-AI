from src.security import scan_security

sample_code = """
import pickle

password = "admin123"

def execute_code(user_input):
    eval(user_input)

def load_data(data):
    return pickle.loads(data)
"""

result = scan_security(sample_code)

print("\n========== CODEGUARDIAN SECURITY SCAN ==========")

for key, value in result.items():
    print(f"{key}: {value}")

print("\n================================================")