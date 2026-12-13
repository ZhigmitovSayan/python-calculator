import base64
import hashlib
from pathlib import Path

text = "Учебный проект"
encoded = base64.b64encode(text.encode("utf-8")).decode()
decoded = base64.b64decode(encoded).decode("utf-8")

print("=== Base64 ===")
print("Original:", text)
print("Encoded:", encoded)
print("Decoded:", decoded)

print()
print("=== SHA-256 ===")

path = Path(__file__).with_name("example.txt")

path.write_text("Training example A", encoding="utf-8")
hash1 = hashlib.sha256(path.read_bytes()).hexdigest()
print("Before:", hash1)

path.write_text("Training example B", encoding="utf-8")
hash2 = hashlib.sha256(path.read_bytes()).hexdigest()
print("After: ", hash2)

print("Hashes are different:", hash1 != hash2)
