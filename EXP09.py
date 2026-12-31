import hashlib

def sha256_text(text):
    return hashlib.sha256(text.encode()).hexdigest()

original = "Approved course content"
modified = "Approved course contents"

h1 = sha256_text(original)
h2 = sha256_text(modified)

print("Original:", h1)
print("Modified:", h2)

if h1 == h2:
    print("Integrity: MATCH")
else:
    print("Integrity: CHANGED")
