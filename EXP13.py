import hashlib

message = "Information Security"

result = hashlib.sha256(message.encode())

print("Original Message:", message)
print("SHA-256 Hash:", result.hexdigest())
