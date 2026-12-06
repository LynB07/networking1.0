import dns.resolver
import sys

subdomain=sys.argv[1]
domain=sys.argv[2]
try:
    ip_value=dns.resolver.resolve(f'{subdomain}.{domain}','4')
    if ip_value:
        print('Subdomain found!')
except dns.reolver.NXDOMAIN:
    print('subdomain not found!')   
    quit() 
      