risks = [
    ("Phishing", 4, 5),
    ("Power failure", 2, 4),
    ("Lost laptop", 3, 4)
]

for name, likelihood, impact in risks:
    score = likelihood * impact

    if score >= 15:
        level = "High"
    elif score >= 8:
        level = "Medium"
    else:
        level = "Low"

    print(f"{name}: score={score}, level={level}")
