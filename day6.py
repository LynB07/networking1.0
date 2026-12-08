import dns.resolver
import sys


domain=sys.argv[1]
with open("subdomains.txt", "r", encoding="utf-8") as f:
    subdomains = [line.strip() for line in f if line.strip()]
    def main():
        try:
          ip_value=dns.resolver.resolve(f'{subdomains}.{domain}','4')
          if ip_value:
           print('Subdomain found!')
        except dns.resolver.NXDOMAIN:
          print('subdomain not found!')   
        quit() 
    main()
