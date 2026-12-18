import socket

HOST = "127.0.0.1"
PORTA = 50007

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORTA))
server.listen()

print("Esperando conexão")

conexao, endereco = server.accept()

print("Você está conectado", endereco)

while True:
    servidor = conexao.recv(2048)
    if not servidor:
        break
    conexao.sendall(servidor)

conexao.close()
server.close()
