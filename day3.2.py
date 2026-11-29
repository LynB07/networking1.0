# socket server side
import socket
s=socket.socket()
print("Socket created succesfully")
# the port could be anything
port=1213
# the double brackets indicate it's one target address
s.bind(('',port))
print("Socket binded to ",port)
# socket in listening mode
s.listen(5)
print("Socket is listening")
# c is the socket instance of the client and the addr is client ip and port
c,addr =s.accept()
print('Got connection from',addr)
# socket only send binary not strings so...
c.send('Thank you for connecting'.encode())
# close connection
c.close()
# break once connection is closed
