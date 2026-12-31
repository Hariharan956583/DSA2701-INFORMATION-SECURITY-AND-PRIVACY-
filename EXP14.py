import hmac
import hashlib

key = b"secretkey"
message = b"Secure Information"

signature = hmac.new(key, message, hashlib.sha256).hexdigest()

print("Message:", message.decode())
print("HMAC:", signature)

verification = hmac.compare_digest(
    signature,
    hmac.new(key, message, hashlib.sha256).hexdigest()
)

print("Integrity Verified:", verification)
