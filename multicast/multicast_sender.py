import socket
import json
import time
import os
import argparse

MULTICAST_GROUP = "224.1.1.1"
PORT = 5007
TTL = 2

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--sensor", required=True)
    parser.add_argument("--value", type=float, required=True)
    parser.add_argument("--sender", required=True)
    args = parser.parse_args()

    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.setsockopt(socket.IPPROTO_IP, socket.IP_MULTICAST_TTL, TTL)

    # Send plain text
    text_msg = f"Hello from {args.sender}".encode()
    sock.sendto(text_msg, (MULTICAST_GROUP, PORT))
    print(f"Sent text: Hello from {args.sender}", flush=True)

    # Send JSON
    payload = {
        "sensor": args.sensor,
        "value": args.value,
        "sender": args.sender,
        "ts": time.time()
    }
    json_msg = json.dumps(payload).encode()
    sock.sendto(json_msg, (MULTICAST_GROUP, PORT))
    print(f'Sent JSON: {json.dumps(payload)}', flush=True)

    # Send binary
    binary_msg = os.urandom(32)
    sock.sendto(binary_msg, (MULTICAST_GROUP, PORT))
    print(f"Sent binary: {len(binary_msg)} bytes", flush=True)

    sock.close()

if __name__ == "__main__":
    main()
