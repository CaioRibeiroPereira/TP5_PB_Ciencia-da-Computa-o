import socket
import ssl

HOST = "127.0.0.1"
PORTA = 8443

contexto = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)

contexto.load_cert_chain(
    certfile="cert.pem",
    keyfile="key.pem"
)

socket_servidor = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)

socket_servidor.bind((HOST, PORTA))
socket_servidor.listen(5)

print("[Servidor] Aguardando conexão TLS...")

conexao, endereco = socket_servidor.accept()

with contexto.wrap_socket(
    conexao,
    server_side=True
) as tls:

    print(
        "[Servidor] Cliente conectado:",
        endereco
    )

    mensagem = tls.recv(1024)

    mensagem = mensagem.decode()

    print(
        "[Servidor] Comando Seguro Recebido:",
        mensagem
    )
