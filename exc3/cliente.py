import socket
import ssl

HOST = "127.0.0.1"
PORTA = 8443

contexto = ssl.create_default_context()

contexto.check_hostname = False
contexto.verify_mode = ssl.CERT_NONE

with socket.create_connection(
    (HOST, PORTA)
) as sock:

    with contexto.wrap_socket(
        sock,
        server_hostname=HOST
    ) as tls:

        comando = (
            "AUTH_TOKEN:XYZ123:"
            "CMD:REBOOT_SERVER"
        )

        tls.send(
            comando.encode()
        )

        print(
            "[Cliente] Comando enviado."
        )
