#!/usr/bin/env python3
"""
Raw Socket HTTP/1.1 Web Server (Zero Frameworks)
Demonstrating how HTTP application text protocol runs over TCP Layer 4 sockets.
"""
import socket

HOST = "0.0.0.0"
PORT = 8080

HTML_BODY = """<!DOCTYPE html>
<html>
<head><title>Raw Socket HTTP Server</title></head>
<body style="font-family: sans-serif; max-width: 600px; margin: 40px auto; line-height: 1.6;">
    <h1 style="color: #2563eb;">🌐 Raw Socket Web Server</h1>
    <p>This response was constructed manually using Python's raw <code>socket</code> library!</p>
    <ul>
        <li><strong>Layer 7:</strong> HTTP/1.1 200 OK</li>
        <li><strong>Layer 4:</strong> TCP Port 8080</li>
        <li><strong>Status:</strong> Connection Established & Handshake Verified</li>
    </ul>
</body>
</html>
"""

def run_web_server():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_sock:
        server_sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server_sock.bind((HOST, PORT))
        server_sock.listen(10)
        print(f"[+] HTTP Server running at http://127.0.0.1:{PORT}/")
        
        while True:
            client_conn, client_addr = server_sock.accept()
            with client_conn:
                raw_request = client_conn.recv(2048).decode("utf-8", errors="replace")
                if not raw_request:
                    continue
                
                # Print first line of HTTP request (e.g. "GET / HTTP/1.1")
                first_line = raw_request.splitlines()[0] if raw_request else "UNKNOWN"
                print(f"[>] Request from {client_addr}: {first_line}")
                
                # Construct raw HTTP/1.1 response according to RFC 9112
                body_bytes = HTML_BODY.encode("utf-8")
                response_headers = (
                    "HTTP/1.1 200 OK\r\n"
                    "Server: RawPythonSocket/1.0\r\n"
                    "Content-Type: text/html; charset=utf-8\r\n"
                    f"Content-Length: {len(body_bytes)}\r\n"
                    "Connection: close\r\n"
                    "\r\n"
                )
                
                client_conn.sendall(response_headers.encode("utf-8") + body_bytes)

if __name__ == "__main__":
    run_web_server()
