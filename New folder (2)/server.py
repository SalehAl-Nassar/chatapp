    import socket
import threading

# List of connected clients
clients = []

def handle_client(client_socket, address):
    print(f"[NEW CONNECTION] {address} connected.")
    
    while True:
        try:
            msg = client_socket.recv(1024).decode()
            if not msg:
                break
            
            broadcast(f"{address}: {msg}", client_socket)
        except:
            break

    client_socket.close()
    clients.remove(client_socket)
    print(f"[DISCONNECTED] {address} left the chat.")

def broadcast(message, sender_socket):
    for client in clients:
        if client != sender_socket:
            try:
                client.send(message.encode())
            except:
                pass

def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind(("0.0.0.0", 5555))
    server.listen()

    print("[SERVER STARTED] Waiting for clients...")

    while True:
        client_socket, address = server.accept()
        clients.append(client_socket)

        thread = threading.Thread(target=handle_client, args=(client_socket, address))
        thread.start()

if __name__ == "__main__":
    main()
