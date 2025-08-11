import socket
from aes_encryptor import decrypt

HOST = '127.0.0.1'
PORT = 65432
PASSWORD = 'SuperSecretPassword123!'

def receive_file(conn):
    encrypted_metadata = conn.recv(8192)
    metadata = decrypt(encrypted_metadata, PASSWORD).decode()
    filename, filesize = metadata.split('|')
    filesize = int(filesize)
    print(f"Receiving file: {filename} ({filesize} bytes)")

    with open(f"received_{filename}", "wb") as f:
        bytes_received = 0
        while bytes_received < filesize:
            encrypted_chunk = conn.recv(16384)
            if not encrypted_chunk:
                break
            try:
                chunk = decrypt(encrypted_chunk, PASSWORD)
            except Exception:
                print("Failed to decrypt chunk!")
                break
            f.write(chunk)
            bytes_received += len(chunk)
            print(f"Received {bytes_received}/{filesize} bytes", end='\r')
    print("\nFile received successfully.")

def start_server():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((HOST, PORT))
        s.listen()
        print(f"Encrypted Server listening on {HOST}:{PORT}...")
        conn, addr = s.accept()
        with conn:
            print(f"Connected by {addr}")
            receive_file(conn)

if __name__ == "__main__":
    start_server()
