text = "INFORMATION SECURITY"
key = "CYBER"
encrypted = ""
j = 0

for char in text:
    if char.isalpha():
        shift = ord(key[j % len(key)].upper()) - ord('A')
        encrypted += chr((ord(char.upper()) - ord('A') + shift) % 26 + ord('A'))
        j += 1
    else:
        encrypted += char

print("Original Text:", text)
print("Key:", key)
print("Encrypted Text:", encrypted)
