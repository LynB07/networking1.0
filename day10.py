import socket
import ssl
import sys

def inspect_tls(domain: str, port: int = 443) -> None:
    context = ssl.create_default_context()

    try:
        with socket.create_connection((domain, port), timeout=5) as sock:
            with context.wrap_socket(sock, server_hostname=domain) as ssock:
                cert = ssock.getpeercert()
                cipher_name, tls_version, secret_bits = ssock.cipher()

                subject = dict(x[0] for x in cert.get("subject", []))
                issuer = dict(x[0] for x in cert.get("issuer", []))
                sans = [entry[1] for entry in cert.get("subjectAltName", [])]

                print(f"[+] Target       : {domain}:{port}")
                print(f"[+] TLS Version  : {tls_version} ({cipher_name}, {secret_bits}-bit)")
                print(f"[+] Common Name  : {subject.get('commonName')}")
                print(f"[+] Issuer       : {issuer.get('organizationName')} ({issuer.get('commonName')})")
                print(f"[+] Valid Until  : {cert.get('notAfter')}")
                print(f"[+] SANs Found   : {', '.join(sans)}")
    except ssl.SSLError as e:
        print(f"[!] SSL/TLS verification error: {e}")
    except Exception as e:
        print(f"[!] Connection failed: {e}")

if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "nmap.org"
    inspect_tls(target)