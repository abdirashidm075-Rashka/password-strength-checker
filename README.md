# Defensive Security: Password Complexity Auditor & Cryptographic Hasher

## 📝 Description
This defensive security utility evaluates password strength based on standard industry complexity requirements (length, casing, numerical data, and special symbols). Additionally, it converts the plaintext input into an irreversible **SHA-256 cryptographic hash**, demonstrating how modern web applications securely store user authentication metrics without exposing raw secrets to a database.

## 🛠️ Features
* **Granular Complexity Rules:** Evaluates credentials against four distinct structural requirements.
* **Dynamic Feedback Engine:** Delivers specific, actionable improvement tasks for weak data inputs.
* **Secure Hashing Implementation:** Converts inputs using Python's native `hashlib` library to generate standard SHA-256 signatures.

## 🚀 How to Run It

### Prerequisites
* Python 3.x installed.

### Execution
1. Clone the repository:
   ```bash
   git clone [https://github.com/YOUR-USERNAME/password-strength-checker.git](https://github.com/YOUR-USERNAME/password-strength-checker.git)
