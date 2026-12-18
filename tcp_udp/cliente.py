import socket

HOST = "127.0.0.1"
PORTA = 50007

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.connect((HOST, PORTA))
server.send(str.encode("Ola mundo"))
dado = server.recv(2048)
print("Mensagem recebida:", dado.decode())
server.close()
