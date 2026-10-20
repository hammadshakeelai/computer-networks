#!/usr/bin/env python3
"""
Simple TCP Echo Server
Demonstrating Layer 4 POSIX socket lifecycle: socket() -> bind() -> listen() -> accept() -> recv() / send()
"""
import socket
import sys

HOST = "127.0.0.1"  # Standard loopback interface address
PORT = 65432        # Non-privileged port (> 1023)

def run_server():
    # 1. Create socket: AF_INET = IPv4, SOCK_STREAM = TCP
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        # Prevent "Address already in use" errors during quick restarts (SO_REUSEADDR)
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        
        # 2. Bind socket to local IP and Port
        s.bind((HOST, PORT))
        
        # 3. Listen for incoming TCP connection requests (Backlog queue = 5)
        s.listen(5)
        print(f"[+] TCP Server listening on {HOST}:{PORT}")
        print("[*] Waiting for 3-Way Handshake from client...")
        
        # 4. Accept connection: Blocks until SYN arrives. Returns new socket for data exchange!
        conn, addr = s.accept()
        with conn:
            print(f"[✓] 3-Way Handshake completed! Connected to client: {addr}")
            while True:
                # 5. Read stream of bytes from socket buffer
                data = conn.recv(1024)
                if not data:
                    print(f"[-] Client {addr} closed connection (received FIN/EOF).")
                    break
                print(f"[>] Received {len(data)} bytes: {data.decode('utf-8', errors='replace')}")
                # 6. Echo bytes straight back to sender
                conn.sendall(data)
                print(f"[<] Echoed {len(data)} bytes back to client.")

if __name__ == "__main__":
    run_server()
