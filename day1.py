# validate ip using python
import ipaddress;
# ip1=ipaddress.ip_address(input("Enter ip:"))
ip1=ipaddress.ip_address('10.1.1.1')
print(f"Ip adress provided is:{ip1}")
print(type(ip1))
print(dir(ip1))

exp=ip1.exploded
print (type(exp))

print(ip1.is_multicast)
print (ip1.is_link_local)
print(ip1.is_loopback)
