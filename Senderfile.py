import socket

PORT = 5000

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)

message = input("Enter message: ")

sock.sendto(message.encode(), ('255.255.255.255', PORT))