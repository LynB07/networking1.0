import dns.resolver
import sys


domain=sys.argv[1]
with open("subdomains.txt", "r", encoding="utf-8") as f:
    subdomains = [line.strip() for line in f if line.strip()]
    def main():
        subdomain_store=[]
        for subdoms in subdomains:
         try:
          ip_value=dns.resolver.resolve(f'{subdoms}.{domain}','A')
          if ip_value:
           subdomain_store.append(f'{subdoms}.{domain}')
           if f'{subdoms}.{domain}'in subdomain_store:
            print(f'{subdoms}.{domain} has been found')
          else:
            pass
         except (dns.resolver.NXDOMAIN,dns.resolver.NoAnswer):
          pass
         except KeyboardInterrupt:
              quit() 
    main()
