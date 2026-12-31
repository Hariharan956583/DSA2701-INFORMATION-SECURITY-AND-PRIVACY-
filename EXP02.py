assets = [
    ("Student database", "Weak administrator password", "Credential theft"),
    ("Web server", "Unpatched software", "Known software exploit"),
    ("Backup drive", "No physical lock", "Theft or loss")
]

for asset, weakness, threat in assets:
    print(f"Asset: {asset}")
    print(f"Vulnerability: {weakness}")
    print(f"Threat: {threat}")
    print()
