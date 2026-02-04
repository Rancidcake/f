import socket

client = socket.socket()
client.connect(("192.168.64.5", 5000))

client.send("Hello from Client-1".encode())
reply = client.recv(1024).decode()
print("Server replied:", reply)

client.close()

