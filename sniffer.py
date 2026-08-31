from scapy.all import sniff, IP, Raw

# ==========================================
# Network Packet Sniffer / Analyzer
# For educational and ethical use ONLY.
# Only run this on networks you own or have
# explicit permission to monitor.
# ==========================================

protocol_names = {
    1: "ICMP",
    6: "TCP",
    17: "UDP"
}

def packet_callback(packet):
    if packet.haslayer(IP):
        src_ip = packet[IP].src
        dst_ip = packet[IP].dst
        proto_num = packet[IP].proto
        proto_name = protocol_names.get(proto_num, f"Other ({proto_num})")
        print(f"Source: {src_ip} -> Destination: {dst_ip} | Protocol: {proto_name}")

        if packet.haslayer(Raw):
            payload = packet[Raw].load
            print(f"  Payload (raw bytes, first 50): {payload[:50]}")
        else:
            print("  No payload data")
    else:
        print("Non-IP packet captured")

def main():
    print("=== Network Packet Sniffer ===")
    print("Educational use only. Only monitor networks you own or have permission to use.\n")

    while True:
        user_input = input("How many packets to capture? (or 'q' to quit): ").strip().lower()

        if user_input == 'q':
            print("Goodbye.")
            break

        try:
            packet_count = int(user_input)
            if packet_count <= 0:
                print("Please enter a number greater than 0.\n")
                continue
        except ValueError:
            print("Please enter a valid number, or 'q' to quit.\n")
            continue

        print(f"\nCapturing {packet_count} packets...\n")
        sniff(prn=packet_callback, count=packet_count)
        print("\nCapture complete.\n")

if __name__ == "__main__":
    main()