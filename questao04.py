from scapy.all import ARP, Ether, srp, sniff
from collections import defaultdict

#Configuração 
REDE    = "192.168.100.0/24"  
GATEWAY = "192.168.100.1"      

# Estruturas de dados
tabela_verdade = {}            # IP  - MAC  
mac_para_ips   = defaultdict(set)  # MAC - {IPs} (para detectar 1 MAC em vários IPs)



# PARTE 1 — Network Scanner
def scanner(rede: str) -> dict:
    """
    Envia ARP Requests 
    Retorna a tabela da verdade dos dispositivos encontrados.
    """
    print(f"[*] Mapeando dispositivos em {rede}...\n")

    pacote   = Ether(dst="ff:ff:ff:ff:ff:ff") / ARP(pdst=rede)
    respostas = srp(pacote, timeout=2, verbose=False)[0]

    for _, recebido in respostas:
        ip  = recebido.psrc
        mac = recebido.hwsrc
        tabela_verdade[ip] = mac
        mac_para_ips[mac].add(ip)

        flag = " -- GATEWAY" if ip == GATEWAY else ""
        print(f"  IP: {ip:<18} MAC: {mac}{flag}")

    print(f"\n[*] {len(tabela_verdade)} dispositivo(s) mapeado(s).\n")
    return tabela_verdade


# PARTE 2 — Packet Sniffer / Detector de ARP Spoofing
def detectar_arp(packet) -> None:
    """
    Analisa cada ARP Reply capturado e verifica dois indicadores de ataque:

    1. Um IP conhecido passou a responder com MAC diferente.
    2. Um mesmo MAC está respondendo por múltiplos IPs distintos.

    Ambos os casos geram alerta, com destaque especial quando o Gateway é alvo.
    """
    if not packet.haslayer(ARP):
        return

    arp = packet[ARP]
    if arp.op != 2:          
        return

    ip  = arp.psrc
    mac = arp.hwsrc

    # Indicador 1: MAC diferente para o mesmo IP
    if ip in tabela_verdade and tabela_verdade[ip] != mac:
        alvo_gateway = (ip == GATEWAY)
        print("\n" + "!" * 52)
        print("  *** ALERTA — ARP SPOOFING DETECTADO ***")
        if alvo_gateway:
            print("  >>> GATEWAY COMPROMETIDO — RISCO CRÍTICO <<<")
        print(f"  IP:           {ip}")
        print(f"  MAC original: {tabela_verdade[ip]}")
        print(f"  MAC recebido: {mac}")
        print("!" * 52 + "\n")

    # Indicador 2: mesmo MAC respondendo por múltiplos IPs 
    mac_para_ips[mac].add(ip)
    ips_desse_mac = mac_para_ips[mac]

    if len(ips_desse_mac) > 1:
        # Filtra apenas IPs que estavam na tabela original (evita falsos positivos)
        ips_na_tabela = [i for i in ips_desse_mac if i in tabela_verdade]
        if len(ips_na_tabela) > 1:
            print("\n" + "~" * 52)
            print("  *** ALERTA — MAC RESPONDENDO POR MÚLTIPLOS IPs ***")
            print(f"  MAC suspeito: {mac}")
            print(f"  IPs associados: {', '.join(sorted(ips_na_tabela))}")
            print("~" * 52 + "\n")

    # Atualiza a tabela dinamicamente para rastrear mudanças futuras
    tabela_verdade[ip] = mac



# Execução 
if __name__ == "__main__":
    scanner(REDE)

    if GATEWAY not in tabela_verdade:
        print(f"Aviso: Gateway {GATEWAY} não foi encontrado na varredura.\n")
    else:
        print(f"MAC do Gateway registrado: {tabela_verdade[GATEWAY]}\n")

    print("Monitorando tráfego ARP.. (Ctrl+C para encerrar)\n")
    sniff(filter="arp", prn=detectar_arp, store=False)
