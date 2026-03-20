import socket

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.connect(("server", 5000))
response = s.recv(1024).decode()
print(f"Received: {response}")
s.close()
