from scapy.all import sniff

broadcast_count = 0
LIMIT = 5

def detect(pkt):
    global broadcast_count

    if pkt.haslayer("Ether"):
        if pkt["Ether"].dst == "ff:ff:ff:ff:ff:ff":
            broadcast_count += 1
            print(f"Broadcast #{broadcast_count}")

            if broadcast_count >= LIMIT:
                print("⚠️ Limit reached. Stopping sniffing...")
                return True   # stops sniff

print("Monitoring broadcast traffic...")

sniff(iface="s1-eth1", prn=detect, store=0, stop_filter=lambda x: detect(x))
