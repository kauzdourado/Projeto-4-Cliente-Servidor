import socket
import json

HOST = 'localhost'
PORTA = 5000

servidor=socket.socket(socket.AF_INET, socket.SOCK_STREAM)
servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

servidor.bind((HOST, PORTA))
servidor.listen()

print("Servidor esperando na porta", PORTA)

conn, endereco = servidor.accept()
print("Conexão estabelecida com:", endereco)

leitor = conn.makefile('r', encoding='utf-8')
