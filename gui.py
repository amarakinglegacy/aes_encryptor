import tkinter as tk
from tkinter import messagebox
from aes_encryptor import encrypt, decrypt

def encrypt_text():
    plaintext = entry_text.get("1.0", tk.END).strip()
    password = entry_password.get().strip()
    if not plaintext or not password:
        messagebox.showwarning("Input Error", "Please enter both text and password.")
        return
    encrypted = encrypt(plaintext, password)
    output_text.delete("1.0", tk.END)
    output_text.insert(tk.END, encrypted)

def decrypt_text():
    encrypted_text = entry_text.get("1.0", tk.END).strip()
    password = entry_password.get().strip()
    if not encrypted_text or not password:
        messagebox.showwarning("Input Error", "Please enter both encrypted text and password.")
        return
    try:
        decrypted = decrypt(encrypted_text, password)
        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, decrypted)
    except Exception:
        messagebox.showerror("Decryption Failed", "Incorrect password or invalid encrypted text.")

# Set up window
root = tk.Tk()
root.title("AES-256-GCM Encryptor")

# Text input
tk.Label(root, text="Input Text:").grid(row=0, column=0, sticky="w")
entry_text = tk.Text(root, height=6, width=50)
entry_text.grid(row=1, column=0, columnspan=2, padx=5, pady=5)

# Password input
tk.Label(root, text="Password:").grid(row=2, column=0, sticky="w")
entry_password = tk.Entry(root, show="*")
entry_password.grid(row=3, column=0, columnspan=2, sticky="ew", padx=5)

# Buttons
btn_encrypt = tk.Button(root, text="Encrypt", command=encrypt_text)
btn_encrypt.grid(row=4, column=0, pady=10)

btn_decrypt = tk.Button(root, text="Decrypt", command=decrypt_text)
btn_decrypt.grid(row=4, column=1, pady=10)

# Output display
tk.Label(root, text="Output:").grid(row=5, column=0, sticky="w")
output_text = tk.Text(root, height=6, width=50)
output_text.grid(row=6, column=0, columnspan=2, padx=5, pady=5)

root.mainloop()
