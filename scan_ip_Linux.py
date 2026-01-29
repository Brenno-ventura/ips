import subprocess
from threading import Thread

# Lista para armazenar quem respondeu
ips_ativos = []

def ping_ip(ip):
    """ Envia um único ping adaptado para Linux """
    # -c 1 (1 pacote)
    # -W 1 (Espera 1 segundo - o Linux costuma aceitar apenas valores inteiros aqui em versões padrão)
    comando = ["ping", "-c", "1", "-W", "1", ip]
    
    # Executa o comando e verifica se o retorno é 0 (sucesso)
    if subprocess.call(comando, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL) == 0:
        ips_ativos.append(ip)

def scan():
    base_rede = "192.168.0."
    print(f"🔎 [LINUX] Escaneando dispositivos ativos em {base_rede}x...")
    
    threads = []
    
    # Dispara pings do final .1 até .254 simultaneamente
    for i in range(1, 255):
        t = Thread(target=ping_ip, args=(base_rede + str(i),))
        t.start()
        threads.append(t)
    
    # Espera todas as threads terminarem
    for t in threads:
        t.join()

    # Ordena os IPs numericamente
    ips_ativos.sort(key=lambda ip: int(ip.split('.')[-1]))

    print("\n✅ IPs encontrados na rede Linux:")
    print("-" * 25)
    for ip in ips_ativos:
        print(f"-> {ip}")
    print("-" * 25)
    print(f"Total: {len(ips_ativos)} dispositivos online.")

if __name__ == "__main__":
    scan()