# how to validate networks
import ipaddress

ip_subnet=ipaddress.ip_network('192.168.0.0/28')
print(dir(ip_subnet))
print(ip_subnet.network_address)
print(ip_subnet.broadcast_address)