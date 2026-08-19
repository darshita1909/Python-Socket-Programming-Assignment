import socket

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

host = "127.0.0.1"
port = 12345

server_socket.bind((host, port))

server_socket.listen(1)

print("Server is waiting for a connection...")

connection, address = server_socket.accept()

print("Connected to:", address)

message = connection.recv(1024).decode()

print("Message received from client:", message)

connection.close()
server_socket.close()

