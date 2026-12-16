import socket  # noqa: F401
import selectors

def main():
    # You can use print statements as follows for debugging, they'll be visible when running tests.
    print("Logs from your program will appear here!")

    # Uncomment the code below to pass the first stage
    
    server_socket = socket.create_server(("localhost", 6379), reuse_port=True)
    server_socket.setblocking(False)
    selector = selectors.DefaultSelector()
    selector.register(server_socket,selectors.EVENT_READ)
    while True:
        events = selector.select()
        for key, mask in events:
            if key.fileobj == server_socket:
                connection, _ = server_socket.accept()
                connection.setblocking(False)
                selector.register(connection,selectors.EVENT_READ)
            else:
                client_socket = key.fileobj
                data = client_socket.recv(1024)
                if not data:
                    selector.unregister(client_socket)
                    client_socket.close()
                    continue
                client_socket.sendall(b"+PONG\r\n")
                
if __name__ == "__main__":
    main()

