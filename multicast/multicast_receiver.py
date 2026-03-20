import socket
import struct
import json
import time
import argparse
import subprocess
import threading

MULTICAST_GROUP = "224.1.1.1"
PORT = 5007

def run_tcpdump():
    proc = subprocess.Popen(
        ["tcpdump", "-l", "-i", "eth0", "-v", "udp", "port", str(PORT)],
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True
    )
    for line in proc.stdout:
        print(line, end="", flush=True)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--duration", type=int, default=15)
    args = parser.parse_args()

    threading.Thread(target=run_tcpdump, daemon=True).start()

    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    sock.bind(("", PORT))

    # Join multicast group
    membership = struct.pack("4sL", socket.inet_aton(MULTICAST_GROUP), socket.INADDR_ANY)
    sock.setsockopt(socket.IPPROTO_IP, socket.IP_ADD_MEMBERSHIP, membership)
    sock.settimeout(args.duration)

    # Simple output
    print(f"Joined multicast group {MULTICAST_GROUP}:{PORT}", flush=True)

    try:
        while True:
            data, addr = sock.recvfrom(4096)
            src = f"{addr[0]}:{addr[1]}"
            try:
                text = data.decode("utf-8")
                try:
                    parsed = json.loads(text)
                    print(f"Received json from {src}: {json.dumps(parsed)}", flush=True)
                except json.JSONDecodeError:
                    print(f"Received text from {src}: {text}", flush=True)
            except UnicodeDecodeError:
                head = data[:8].hex()
                print(f"Received binary from {src}: [binary] {len(data)} bytes, head={head}", flush=True)
    except socket.timeout:
        pass

    # Leave multicast group
    sock.setsockopt(socket.IPPROTO_IP, socket.IP_DROP_MEMBERSHIP, membership)
    print("Leaving multicast group", flush=True)
    sock.close()

if __name__ == "__main__":
    main()
