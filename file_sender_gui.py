import tkinter as tk
from tkinter import filedialog, messagebox
import threading
import os
from aes_encryptor import encrypt
import socket

HOST = '127.0.0.1'
PORT = 65432
PASSWORD = 'SuperSecretPassword123!'

class FileSenderGUI(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Encrypted File Sender")
        self.geometry("450x250")
        self.configure(padx=20, pady=20)
        
        self.filename = None
        
        self.label = tk.Label(self, text="Choose a file to send:", font=("Helvetica", 14))
        self.label.pack(pady=(0,10))
        
        self.file_info = tk.Label(self, text="No file selected", fg="gray")
        self.file_info.pack()
        
        self.btn_browse = tk.Button(self, text="Browse Files", command=self.browse_file, bg="#5A9", fg="white", font=("Helvetica", 12), relief="raised", bd=3)
        self.btn_browse.pack(pady=10, ipadx=10, ipady=5)
        
        self.btn_send = tk.Button(self, text="Send Encrypted File", command=self.send_file_thread, bg="#39F", fg="white", font=("Helvetica", 12, "bold"), state="disabled", relief="raised", bd=3)
        self.btn_send.pack(pady=10, ipadx=10, ipady=5)
        
        self.status = tk.Label(self, text="", fg="#555", font=("Helvetica", 11))
        self.status.pack(pady=5)
    
    def browse_file(self):
        file = filedialog.askopenfilename()
        if file:
            self.filename = file
            size_kb = os.path.getsize(file) / 1024
            self.file_info.config(text=f"Selected: {os.path.basename(file)} ({size_kb:.2f} KB)", fg="#333")
            self.btn_send.config(state="normal")
            self.status.config(text="")
        else:
            self.file_info.config(text="No file selected", fg="gray")
            self.btn_send.config(state="disabled")
            self.status.config(text="")
    
    def send_file_thread(self):
        self.btn_send.config(state="disabled")
        self.status.config(text="Sending file...")
        threading.Thread(target=self.send_file).start()
    
    def send_file(self):
        try:
            filesize = os.path.getsize(self.filename)
            metadata = f"{os.path.basename(self.filename)}|{filesize}".encode()
            encrypted_metadata = encrypt(metadata, PASSWORD)

            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.connect((HOST, PORT))
                s.sendall(encrypted_metadata)

                with open(self.filename, "rb") as f:
                    while True:
                        chunk = f.read(4096)
                        if not chunk:
                            break
                        encrypted_chunk = encrypt(chunk, PASSWORD)
                        s.sendall(encrypted_chunk)

            self.status.config(text="File sent successfully! 🎉", fg="#2a7a2a")
        except Exception as e:
            self.status.config(text=f"Error: {e}", fg="#aa2222")
        finally:
            self.btn_send.config(state="normal")

if __name__ == "__main__":
    app = FileSenderGUI()
    app.mainloop()
