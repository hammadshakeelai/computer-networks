#!/usr/bin/env python3
"""
Simple TCP Echo Client
Demonstrating client socket lifecycle: socket() -> connect() -> sendall() -> recv() -> close()
"""
import socket
import time

HOST = "127.0.0.1"  # Server IP
PORT = 65432        # Server Port

def run_client():
    # 1. Create IPv4 TCP socket
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        print(f"[*] Initiating TCP 3-Way Handshake with {HOST}:{PORT}...")
        t0 = time.perf_counter()
        
        # 2. Connect: Sends SYN, waits for SYN-ACK, returns ACK
        s.connect((HOST, PORT))
        rtt_handshake = (time.perf_counter() - t0) * 1000
        print(f"[✓] Handshake successful! Connect RTT: {rtt_handshake:.2f} ms")
        
        # 3. Transmit payload
        message = "Hello from Layer 4! Testing TCP byte-stream reliability."
        print(f"[>] Sending payload: '{message}'")
        s.sendall(message.encode("utf-8"))
        
        # 4. Receive echoed response
        data = s.recv(1024)
        print(f"[<] Received echo: '{data.decode('utf-8')}'")
        
        # 5. Context manager exits: sends FIN packet (4-way teardown)
    print("[*] Connection gracefully closed (4-Way Teardown complete).")

if __name__ == "__main__":
    run_client()
