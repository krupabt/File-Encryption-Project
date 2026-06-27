# file_encryption.py
# -----------------------------------------------------
# File Encryption and Decryption using Fernet (Symmetric Encryption)
# Subject: Data Privacy and Security
# -----------------------------------------------------

from cryptography.fernet import Fernet

# Step 1: Generate and save a key
def generate_key():
    key = Fernet.generate_key()
    with open("secret.key", "wb") as key_file:
        key_file.write(key)
    print("✅ Encryption key generated and saved as 'secret.key'")

# Step 2: Load the previously generated key
def load_key():
    try:
        return open("secret.key", "rb").read()
    except FileNotFoundError:
        print("❌ Key file not found! Please generate the key first (Option 1).")
        return None

# Step 3: Encrypt a file
def encrypt_file(filename):
    key = load_key()
    if key is None:
        return
    fernet = Fernet(key)
    try:
        with open(filename, "rb") as file:
            original = file.read()
        encrypted = fernet.encrypt(original)
        with open(filename, "wb") as encrypted_file:
            encrypted_file.write(encrypted)
        print(f"🔒 '{filename}' has been encrypted successfully!")
    except FileNotFoundError:
        print(f"❌ File '{filename}' not found!")

# Step 4: Decrypt a file
def decrypt_file(filename):
    key = load_key()
    if key is None:
        return
    fernet = Fernet(key)
    try:
        with open(filename, "rb") as enc_file:
            encrypted = enc_file.read()
        decrypted = fernet.decrypt(encrypted)
        with open(filename, "wb") as dec_file:
            dec_file.write(decrypted)
        print(f"🔓 '{filename}' has been decrypted successfully!")
    except FileNotFoundError:
        print(f"❌ File '{filename}' not found!")
    except Exception:
        print(f"⚠️ Error: '{filename}' may not be encrypted or key is invalid!")

# Step 5: Menu-driven interface
def main():
    while True:
        print("\n--- File Encryption & Decryption System ---")
        print("1. Generate Key")
        print("2. Encrypt File")
        print("3. Decrypt File")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == '1':
            generate_key()
        elif choice == '2':
            filename = input("Enter filename to encrypt: ")
            encrypt_file(filename)
        elif choice == '3':
            filename = input("Enter filename to decrypt: ")
            decrypt_file(filename)
        elif choice == '4':
            print("Goodbye! 👋")
            break
        else:
            print("Invalid choice! Please enter 1–4.")

if __name__ == "__main__":
    main()
