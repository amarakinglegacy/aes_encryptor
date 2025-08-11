from aes_encryptor import encrypt, decrypt

def run_cli():
    print("Strong AES-256-GCM Encryption / Decryption")
    while True:
        choice = input(
            "\nChoose an option:\n"
            "1) Encrypt\n"
            "2) Decrypt\n"
            "3) Exit\n> "
        ).strip()

        if choice == '1':
            plaintext = input("Enter text to encrypt: ")
            password = input("Enter password: ")
            encrypted_text = encrypt(plaintext, password)
            print("\nEncrypted text:\n" + encrypted_text)

        elif choice == '2':
            encrypted_text = input("Enter text to decrypt: ")
            password = input("Enter password: ")
            try:
                decrypted_text = decrypt(encrypted_text, password)
                print("\nDecrypted text:\n" + decrypted_text)
            except Exception:
                print("Decryption failed! Check your password and encrypted data.")

        elif choice == '3':
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please choose 1, 2, or 3.")
