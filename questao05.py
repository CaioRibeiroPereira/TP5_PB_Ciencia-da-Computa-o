import subprocess
import json
import nmap
import re
import socket


# CONFIGURAÇÃO DOS ALVOS

ALVO_DNS = "scanme.nmap.org"
ALVO_NMAP = "127.0.0.1"
PORTA_ALVO = "8080"


# PARTE 1 - DNSRECON

def executar_dnsrecon(alvo):
    print("\n--- Executando DNSRecon...")

    try:
        cmd = [
            "dnsrecon",
            "-d", alvo,
            "-t", "std",
            "-D", "subdomains-top1mil-5000.txt",  # brute force
            "-T", "10"
        ]

        resultado = subprocess.run(cmd, capture_output=True, text=True)
        output = resultado.stdout

        dados = {
            "A": [],
            "AAAA": [],
            "MX": [],
            "NS": [],
            "TXT": [],
            "subdominios": []
        }

        for linha in output.split("\n"):
            linha = linha.strip()

            # registros DNS
            if "A " in linha:
                dados["A"].append(linha)

            if "AAAA" in linha:
                dados["AAAA"].append(linha)

            if "MX" in linha:
                dados["MX"].append(linha)

            if "NS" in linha:
                dados["NS"].append(linha)

            if "TXT" in linha:
                dados["TXT"].append(linha)

            # subdomínios
            match = re.search(r'([a-zA-Z0-9.-]+\.' + re.escape(alvo) + r')', linha)
            if match:
                dados["subdominios"].append(match.group(1))

        return dados

    except Exception as e:
        print(f"[ERRO DNSRecon] {e}")
        return {
            "A": [], "AAAA": [], "MX": [],
            "NS": [], "TXT": [], "subdominios": []
        }



# RESOLVER SUBDOMÍNIOS

def resolver_hosts(dns_data, alvo_principal):
    hosts = set()

    # alvo principal sempre entra
    hosts.add(ALVO_NMAP)

    for sub in dns_data["subdominios"]:
        try:
            ip = socket.gethostbyname(sub)
            hosts.add(sub)
            hosts.add(ip)
        except:
            hosts.add(sub)

    return list(hosts)



# PARTE 2 - NMAP


def executar_nmap(lista_alvos, porta):
    print("\n--- Executando Nmap...")

    scanner = nmap.PortScanner()

    resultados = {}

    try:
        scanner.scan(
            hosts=" ".join(lista_alvos),
            ports=porta,
            arguments="-sV --script=vuln -Pn --top-ports 100"
        )

        for host in scanner.all_hosts():

            host_info = {
                "estado": scanner[host].state(),
                "portas": []
            }

            for proto in scanner[host].all_protocols():
                for port in scanner[host][proto]:

                    pinfo = scanner[host][proto][port]

                    host_info["portas"].append({
                        "porta": port,
                        "estado": pinfo.get("state", ""),
                        "servico": pinfo.get("name", ""),
                        "versao": pinfo.get("version", ""),
                        "produto": pinfo.get("product", ""),
                        "scripts": pinfo.get("script", {})
                    })

            resultados[host] = host_info

        return resultados

    except Exception as e:
        print(f"[ERRO Nmap] {e}")
        return {}



# RELATÓRIO FINAL


def gerar_relatorio(dns_data, nmap_data):

    relatorio = {
        "alvo_dns": ALVO_DNS,
        "alvos_nmap": list(nmap_data.keys()),
        "dnsrecon": dns_data,
        "nmap": nmap_data
    }

    with open("relatorio_recon.json", "w") as f:
        json.dump(relatorio, f, indent=4)

    print("\n" + "=" * 60)
    print("RELATÓRIO AUTOMATIZADO DE SUPERFÍCIE DE ATAQUE")
    print("=" * 60)

    print(f"\n[+] Alvo DNS: {ALVO_DNS}")
    print(f"[+] Alvo Nmap: {ALVO_NMAP}:{PORTA_ALVO}")

    print("\n[1] RESULTADOS DNS (dnsrecon)")
    print("- A:", dns_data["A"])
    print("- AAAA:", dns_data["AAAA"])
    print("- MX:", dns_data["MX"])
    print("- NS:", dns_data["NS"])
    print("- TXT:", dns_data["TXT"])
    print("- Subdomínios:", dns_data["subdominios"])

    print("\n[2] RESULTADOS DA VARREDURA (Nmap + NSE)")

    for host, info in nmap_data.items():

        print("\n" + "-" * 60)
        print(f"Hospedeiro: {host}")
        print(f"Estado: {info['estado']}")
        print("-" * 60)

        for p in info["portas"]:
            print(f"Porta: {p['porta']}/TCP -> {p['estado']} | Serviço: {p['servico']} {p['versao']}")

            if p["scripts"]:
                for k, v in p["scripts"].items():
                    print(f"↳ [NSE {k}]: {v[:120]}...")


    print("\n[+] Arquivo salvo em: relatorio_recon.json")



# MAIN
if __name__ == "__main__":
    dns = executar_dnsrecon(ALVO_DNS)

    hosts = resolver_hosts(dns, ALVO_DNS)

    nmap_data = executar_nmap(hosts, PORTA_ALVO)

    gerar_relatorio(dns, nmap_data)
