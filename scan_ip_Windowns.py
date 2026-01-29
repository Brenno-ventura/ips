import subprocess
from threading import Thread
import socket

# Lista para armazenar quem respondeu
ips_ativos = []

def ping_ip(ip):
    """ Envia um único ping. Se responder, adiciona na lista. """
    # -n 1 (1 pacote), -w 200 (espera 200ms pela resposta)
    comando = ["ping", "-n", "1", "-w", "200", ip]
    if subprocess.call(comando, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL) == 0:
        ips_ativos.append(ip)

def scan():
    base_rede = "192.168.0."
    print(f"🔎 Escaneando dispositivos ativos em {base_rede}x...")
    
    threads = []
    
    # Dispara pings do final .1 até .254 simultaneamente
    for i in range(1, 255):
        t = Thread(target=ping_ip, args=(base_rede + str(i),))
        t.start()
        threads.append(t)
    
    # Espera todas as threads terminarem
    for t in threads:
        t.join()

    # Ordena os IPs numericamente antes de exibir
    ips_ativos.sort(key=lambda ip: int(ip.split('.')[-1]))

    print("\n✅ IPs encontrados:")
    print("-" * 20)
    for ip in ips_ativos:
        print(f"-> {ip}")
    print("-" * 20)
    print(f"Total: {len(ips_ativos)} dispositivos online.")

if __name__ == "__main__":
    scan()