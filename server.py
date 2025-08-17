import socket
import threading
import sys

# Create TCP socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind(("127.0.0.1", 12346))  # Bind server to localhost and port 12346
server_socket.listen(5)

print("Chat server started...")

clients = []  # List to keep track of connected clients

def broadcast(msg: str, client_soc):
    """
    Send message to all connected clients except the sender.
    """
    for soc in clients:
        if soc != client_soc:
            try:
                soc.sendall(msg.encode())
            except:
                pass

def handle_client(client_socket, addr):
    """
    Handle messages from a connected client.
    """
    clients.append(client_socket)
    print(f"Connection from {addr} : Total clients : {len(clients)}")

    while True:
        try:
            message = client_socket.recv(1024).decode()
            if not message:
                break

            if 'bye' in message.lower().strip():
                broadcast(f"{addr} : Left the chat", client_socket)
                clients.remove(client_socket)
                print(f"Client {addr} disconnected. Clients left: {len(clients)}")
                break

            broadcast(f"{addr} : {message}", client_socket)
        except:
            break

    client_socket.close()

# Accept new clients
try:
    while True:
        conn, addr = server_socket.accept()
        thread = threading.Thread(target=handle_client, args=(conn, addr))
        thread.start()

except KeyboardInterrupt:
    print("\nShutting down server gracefully...")
    for client in clients:
        try:
            client.sendall(".exit Server is shutting down.".encode())
        except:
            pass
    server_socket.close()
    sys.exit(0)
