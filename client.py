import socket

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

host = "127.0.0.1"
port = 12345

client_socket.connect((host, port))

message = input("Enter a message: ")

client_socket.send(message.encode())

client_socket.close()