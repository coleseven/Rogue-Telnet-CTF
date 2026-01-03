# -*- coding: utf-8 -*-
"""
Created on Sat Jan  3 10:55:16 2026

@author: jones
"""

#!/usr/bin/env python3
import socket
import subprocess
import os

HOST = "0.0.0.0"
PORT = 7777

# Command-only whitelist
ALLOWED = [
    "ls",
    "pwd",
    "whoami",
    "id",
    "printenv",
    "cat",
    "find"
]

def handle_client(conn):
    conn.sendall(b"Welcome to the vulnerable telnet server\n")

    while True:
        conn.sendall(b"$ ")
        data = conn.recv(1024)
        if not data:
            break

        cmd = data.decode().strip()

        if cmd in ("exit", "quit"):
            break

        parts = cmd.split()
        if not parts:
            continue

        # only check the command name
        if parts[0] not in ALLOWED:
            conn.sendall(b"Command not allowed\n")
            continue

        try:
            result = subprocess.run(
                parts,
                capture_output=True,
                text=True,
                shell=False
            )
            conn.sendall(result.stdout.encode())
        except Exception:
            conn.sendall(b"Error running command\n")

    conn.close()

def main():
    os.chdir("/home/cole/Documents")
#FLAG{CURIOSITYCHECK}
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind((HOST, PORT))
    s.listen(5)
    print(f"Listening on {PORT}")

    while True:
        conn, addr = s.accept()
        handle_client(conn)

if __name__ == "__main__":
    main()
