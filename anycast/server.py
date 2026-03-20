import socket
import os

# Each container gets a unique SERVER_NAME via environment variable
server_name = os.environ.get("SERVER_NAME", "unknown")

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.bind(("0.0.0.0", 5000))
s.listen()
print(f"Server ready on port 5000", flush=True)

while True:
    conn, addr = s.accept()
    print(f"Accepted connection from {addr}", flush=True)
    conn.send(f"Hello from {server_name}".encode())
    print(f"Sent: Hello from {server_name}", flush=True)
    conn.close()
