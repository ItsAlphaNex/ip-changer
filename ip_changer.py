#!/usr/bin/env python3
"""AlphaNex IP Changer - rotate Tor exit IP on Linux/Termux.
Requires tor running with ControlPort 9051 (no password or cookie auth)."""
import socket, time, sys, urllib.request

def tor_new_identity():
    try:
        s = socket.create_connection(("127.0.0.1", 9051), timeout=5)
        s.sendall(b'AUTHENTICATE ""\r\nSIGNAL NEWNYM\r\nQUIT\r\n')
        s.recv(4096); s.close(); return True
    except Exception as e:
        print("Tor control error:", e); return False

def current_ip():
    try:
        req = urllib.request.Request("https://api.ipify.org")
        # via Tor SOCKS if PySocks available, else direct
        try:
            import socks
            socks.setdefaultproxy(socks.PROXY_TYPE_SOCKS5, "127.0.0.1", 9050)
            socket.socket = socks.socksocket
        except ImportError:
            pass
        return urllib.request.urlopen(req, timeout=15).read().decode()
    except Exception as e:
        return f"unknown ({e})"

if __name__ == "__main__":
    interval = int(sys.argv[1]) if len(sys.argv) > 1 else 30
    print("AlphaNex IP Changer - Ctrl+C to stop")
    while True:
        print("IP:", current_ip())
        time.sleep(interval)
        tor_new_identity()
