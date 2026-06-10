import re

user_input = input("Enter Input:' OR 1=1 -- ")

sql_patterns = [
    r"(\bor\b|\band\b)\s+\d+=\d+",
    r"('|\")\s*or\s*('|\")",
    r"union\s+select",
    r"drop\s+table",
    r"insert\s+into",
    r"delete\s+from",
    r"--",
    r";"
]

detected = False

for pattern in sql_patterns:
    if re.search(pattern, user_input, re.IGNORECASE):
        detected = True
        break

print("\nSQL Injection Detection Result")
print("-" * 35)

if detected:
    print("⚠ Potential SQL Injection Pattern Detected")
else:
    print("✓ No SQL Injection Pattern Detected")