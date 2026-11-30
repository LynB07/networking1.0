import socket

target_host = "scanme.nmap.org"
ports_to_probe = [21, 22, 25, 80, 53, 110, 143]

try:
    target_ip = socket.gethostbyname(target_host)
    print(f"Successfully resolved {target_host} -> {target_ip}\n")
except socket.gaierror:
    print("DNS resolution failed for target host")
    raise SystemExit

for port in ports_to_probe:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(1.5)
        result = s.connect_ex((target_ip, port))

        if result == 0:
            banner = "No banner returned"
            try:
                if port in (80, 8080):
                    # returns the http value of that port
                    s.sendall(b"HEAD / HTTP/1.1\r\nHost: scanme.nmap.org\r\n\r\n")
                raw_data = s.recv(1024)
                if raw_data:
                    banner = raw_data.decode("utf-8", errors="ignore").splitlines()[0]
            except socket.timeout:
                banner = "Connected (service waited for specific protocol input)"
            except OSError:
                pass

            print(f"[+] Port {port:<5} OPEN   | Banner: {banner}")
        elif result == 10060:
            print(f"[-] Port {port:<5} FILTERED (no response)")
        else:
            print(f"[-] Port {port:<5} CLOSED (code {result})")