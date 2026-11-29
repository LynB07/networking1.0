# creating sockets,,gonna connect to google using socket
# AF_INET signifying IPV4 and SOCK_STREAM TCP connection
import socket 
# system specific parameters and functions
import sys

try:
    s=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    print("socket successfully created")
except socket.error as err:
    print("Socket creation failed with error " ,err)
#default port for socket
port=80
try:
    host_ip=socket.gethostbyname('www.google.com')
except socket.gaierror:
 print("There was an error resolving the host")
 sys.exit()

s.connect((host_ip,port))
print("The socket has successfully connected to google")
