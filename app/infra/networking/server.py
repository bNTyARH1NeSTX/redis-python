import socket  # noqa: F401
import selectors

class RedisServer:
    def __init__(self, host:str,port:int):
        self.host = host
        self.port = port
        self.selector = selectors.DefaultSelector()
            
    def accept_connection(self,server_socket):
                connection, _ = server_socket.accept()
                connection.setblocking(False)
                self.selector.register(connection,selectors.EVENT_READ)
    
    def close_connection(self, client_socket):
        self.selector.unregister(client_socket)
        client_socket.close()
    
    def handle_client(self,client_socket):
                data = client_socket.recv(1024)
                if not data:
                    self.close_connection(client_socket)
                    return
                
    def run (self):
        server_socket = socket.create_server(
            (self.host, self.port), 
            reuse_port=True
            )
        server_socket.setblocking(False)
        self.selector.register(server_socket,selectors.EVENT_READ)
        
        while True:
            events = self.selector.select()
            
            for key, maks in events:
                if key.fileobj == server_socket:
                    self.accept_connection(server_socket)
                else:
                    self.handle_client(key.fileobj)

        