import scapy.all as scapy
print("Iniciando a captura de pacotes. Aperte Ctrl+C para interromper.")

# capturando pacotes
packets = scapy.sniff()

# sumario de todos pacotes capturados
#packets.summary()

# looping em todos os pacotes capturados
for packet in packets:
# verificando um cabe¸calho
 if packet.haslayer("UDP"):
    # packet.show()
    print("+--------------------------------------------------------------+")
    print("|                        PACOTE UDP                            |")
    print("+--------------------------------------------------------------+")
    print(f"| Porta de origem: {packet['UDP'].sport} | Porta destino: {packet['UDP'].dport}")
    print("+--------------------------------------------------------------+")    
    print(f"| Tamanho: {packet['UDP'].len} | Checksum: {packet['UDP'].chksum}")
    print("+--------------------------------------------------------------+") 

 if packet.haslayer("TCP"):
    print("+--------------------------------------------------------------+")
    print("|                        PACOTE TCP                            |")
    print("+--------------------------------------------------------------+")
    print(f"| Porta origem: {packet['TCP'].sport:<10} | Porta destino: {packet['TCP'].dport:<10}")
    print("+--------------------------------------------------------------+")
    print(f"| Número sequência: {packet['TCP'].seq:<32}")
    print("+--------------------------------------------------------------+")
    print(f"| Número de ACK: {packet['TCP'].ack:<34}")
    print("+--------------------------------------------------------------+")
    print(f"| Offset: {packet['TCP'].dataofs:<3} | Flags: {packet['TCP'].flags} | Janela: {packet['TCP'].window:<5}")
    print("+--------------------------------------------------------------+")
    print(f"| Checksum: {packet['TCP'].chksum}")
    print("+--------------------------------------------------------------+")

