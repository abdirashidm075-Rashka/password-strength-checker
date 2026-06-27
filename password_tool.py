import hashlib
import re

print("-" * 50)
print("🔐 DEFENSIVE SEC: PASSWORD AUDIT & HASHING TOOL 🔐")
print("-" * 50)

password = input("Enter a password to test and hash: ")

# 1. Password Strength Evaluation Logic
score = 0
feedback = []

if len(password) >= 8:
    score += 1
else:
    feedback.append("❌ Too short (Must be 8+ characters)")

if re.search(r"[A-Z]", password):
    score += 1
else:
    feedback.append("❌ Missing an Uppercase letter (A-Z)")

if re.search(r"[a-z]", password):
    score += 1

if re.search(r"\d", password):
    score += 1
else:
    feedback.append("❌ Missing a Number (0-9)")

if re.search(r"[!@#$%^&*(),.?\":{}|<>_]", password):
    score += 1
else:
    feedback.append("❌ Missing a Special Character (e.g., @, $, !)")

# Determine Strength Rating
if score == 5:
    rating = "STRONG 💪"
elif 3 <= score < 5:
    rating = "MEDIUM ⚠️"
else:
    rating = "WEAK 🚨"

# 2. Cryptographic Hashing Logic (SHA-256)
password_bytes = password.encode('utf-8')
sha256_hash = hashlib.sha256(password_bytes).hexdigest()

# Print Results Out
print("\n" + "=" * 40)
print(f"Password Rating: {rating}")
print("=" * 40)

if feedback:
    print("Security Improvements Needed:")
    for item in feedback:
        print(item)
else:
    print("✅ Excellent choice! Password meets security criteria.")

print(f"\n🔒 Resulting SHA-256 Hash:\n{sha256_hash}")
print("-" * 50)
