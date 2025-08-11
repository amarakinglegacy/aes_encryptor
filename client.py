import socket
import os
from aes_encryptor import encrypt

HOST = '127.0.0.1'
PORT = 65432
PASSWORD = 'SuperSecretPassword123!'

def send_file(filename):
    filesize = os.path.getsize(filename)
    metadata = f"{os.path.basename(filename)}|{filesize}".encode()
    encrypted_metadata = encrypt(metadata, PASSWORD)

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((HOST, PORT))
        print(f"Connected to encrypted server at {HOST}:{PORT}")

        # Send metadata first
        s.sendall(encrypted_metadata)

        with open(filename, "rb") as f:
            while True:
                chunk = f.read(4096)
                if not chunk:
                    break
                encrypted_chunk = encrypt(chunk, PASSWORD)
                s.sendall(encrypted_chunk)
        print("File sent successfully.")

if __name__ == "__main__":
    filename = input("Enter the path of the file to send: ")
    send_file(filename)
