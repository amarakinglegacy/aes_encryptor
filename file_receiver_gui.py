import tkinter as tk
from tkinter import messagebox
import threading
import socket
from aes_encryptor import decrypt
import os

HOST = '127.0.0.1'
PORT = 65432
PASSWORD = 'SuperSecretPassword123!'

class FileReceiverGUI(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Encrypted File Receiver")
        self.geometry("450x250")
        self.configure(padx=20, pady=20)
        
        self.label = tk.Label(self, text="Waiting for file...", font=("Helvetica", 14))
        self.label.pack(pady=(0,10))
        
        self.status = tk.Label(self, text="", fg="#555", font=("Helvetica", 11))
        self.status.pack(pady=5)
        
        self.btn_start = tk.Button(self, text="Start Listening", command=self.start_listening, bg="#39F", fg="white", font=("Helvetica", 12, "bold"), relief="raised", bd=3)
        self.btn_start.pack(pady=20, ipadx=10, ipady=5)
        
        self.file_info = tk.Label(self, text="", fg="#333", font=("Helvetica", 12))
        self.file_info.pack()
        
        self.listening = False

    def start_listening(self):
        if not self.listening:
            self.listening = True
            self.btn_start.config(state="disabled", text="Listening...")
            threading.Thread(target=self.listen_for_file).start()

    def listen_for_file(self):
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.bind((HOST, PORT))
                s.listen()
                self.status.config(text="Server listening for incoming files...")
                conn, addr = s.accept()
                with conn:
                    self.status.config(text=f"Connected by {addr}")
                    self.receive_file(conn)
        except Exception as e:
            self.status.config(text=f"Error: {e}", fg="#aa2222")
        finally:
            self.listening = False
            self.btn_start.config(state="normal", text="Start Listening")

    def receive_file(self, conn):
        try:
            encrypted_metadata = conn.recv(8192)
            metadata = decrypt(encrypted_metadata, PASSWORD).decode()
            filename, filesize = metadata.split('|')
            filesize = int(filesize)
            self.file_info.config(text=f"Receiving: {filename} ({filesize} bytes)")
            
            with open(f"received_{filename}", "wb") as f:
                bytes_received = 0
                while bytes_received < filesize:
                    encrypted_chunk = conn.recv(16384)
                    if not encrypted_chunk:
                        break
                    try:
                        chunk = decrypt(encrypted_chunk, PASSWORD)
                    except Exception:
                        self.status.config(text="Failed to decrypt chunk!", fg="#aa2222")
                        return
                    f.write(chunk)
                    bytes_received += len(chunk)
                    self.status.config(text=f"Received {bytes_received}/{filesize} bytes")
            
            self.status.config(text="File received successfully! 🎉", fg="#2a7a2a")
        except Exception as e:
            self.status.config(text=f"Error during file reception: {e}", fg="#aa2222")

if __name__ == "__main__":
    app = FileReceiverGUI()
    app.mainloop()
