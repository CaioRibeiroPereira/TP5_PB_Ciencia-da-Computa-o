import pcapy

INTERFACE = "lo"

print(
    "[*] Iniciando captura "
    "na porta 8443..."
)

captura = pcapy.open_live(
    INTERFACE,
    65536,
    1,
    100
)

captura.setfilter(
    "tcp port 8443"
)

while True:

    cabecalho, pacote = captura.next()

    if not pacote:
        continue

    print(
        "\n[+] Pacote TCP Capturado!"
    )

    payload = pacote[-80:]

    print(
        "[Dados Brutos]:",
        repr(payload)
    )

    texto = ""

    for byte in payload:

        caractere = chr(byte)

        if caractere.isprintable():
            texto += caractere

    print(
        "[Texto Convertido]:",
        texto
    )

    if "AUTH_TOKEN" in texto:

        print(
            "[!] TOKEN ENCONTRADO"
        )

    else:

        print(
            "[-] AUTH_TOKEN NÃO encontrado."
        )
