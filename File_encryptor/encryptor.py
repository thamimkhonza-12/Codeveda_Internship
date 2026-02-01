# encryptor.py
from cryptography.fernet import Fernet
import os

# 1️⃣ Generate or load key
def generate_key():
    if not os.path.exists("key.key"):
        key = Fernet.generate_key()
        with open("key.key", "wb") as key_file:
            key_file.write(key)
        print("✅ Encryption key generated and saved as key.key")
    else:
        print("🔑 Key already exists, using key.key")

def load_key():
    return open("key.key", "rb").read()

# 2️⃣ Encrypt file
def encrypt_file(file_path):
    key = load_key()
    f = Fernet(key)
    try:
        with open(file_path, "rb") as file:
            data = file.read()

        encrypted_data = f.encrypt(data)

        encrypted_file = file_path + ".enc"
        with open(encrypted_file, "wb") as file:
            file.write(encrypted_data)

        print(f"🔒 File encrypted successfully! Saved as {encrypted_file}")

    except FileNotFoundError:
        print("❌ File not found!")

# 3️⃣ Decrypt file
def decrypt_file(file_path):
    key = load_key()
    f = Fernet(key)
    try:
        with open(file_path, "rb") as file:
            encrypted_data = file.read()

        decrypted_data = f.decrypt(encrypted_data)

        decrypted_file = file_path.replace(".enc", ".dec")
        with open(decrypted_file, "wb") as file:
            file.write(decrypted_data)

        print(f"🔓 File decrypted successfully! Saved as {decrypted_file}")

    except FileNotFoundError:
        print("❌ File not found!")
    except Exception:
        print("❌ Decryption failed. Make sure it's the correct file.")

# 4️⃣ User menu
def main():
    generate_key()
    while True:
        print("\n=== File Encryptor/Decryptor ===")
        print("1. Encrypt a file")
        print("2. Decrypt a file")
        print("3. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            path = input("Enter path of file to encrypt: ")
            encrypt_file(path)
        elif choice == "2":
            path = input("Enter path of file to decrypt: ")
            decrypt_file(path)
        elif choice == "3":
            print("Exiting...")
            break
        else:
            print("❌ Invalid choice. Try again.")

if __name__ == "__main__":
    main()
