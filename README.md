# 🔐 Python Password Manager

A simple **command-line password manager** built in Python.  
It encrypts and decrypts saved account passwords using the **cryptography** library with **Fernet symmetric encryption** and **PBKDF2-HMAC (SHA-256) key derivation**.  

---

## ✨ Features
- Master password required to unlock and derive the encryption key  
- Secure password storage using **AES-128 under the hood (Fernet)**  
- Key derivation using **PBKDF2-HMAC with SHA-256**  
- Add new account credentials (account name + password)  
- View stored passwords (decrypted in real-time)  
- Data stored locally in `passwords.txt`  

---

## 🚀 Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/python-password-manager.git
   cd python-password-manager
