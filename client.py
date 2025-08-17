import socket
import sys
import threading

# Connect to the server
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect(("127.0.0.1", 12346))

running = True  # Shared flag between threads

def recv_msg():
    """
    Receive messages from the server and display them.
    """
    global running
    while running:
        try:
            msg = client_socket.recv(1024).decode()
            if not msg:
                break

            elif ".exit" in msg:
                print("\n⚠️ Server closed the connection.")
                running = False
                break
            else:
                # Clear current line and print incoming message
                sys.stdout.write('\r' + ' ' * 80 + '\r')
                print(msg)
                sys.stdout.write("You: ")
                sys.stdout.flush()
        except:
            break
    client_socket.close()

def send_msg():
    """
    Send user input messages to the server.
    """
    global running
    while running:
        try:
            msg = input("You: ")
            client_socket.sendall(msg.encode())
            if "bye" in msg.lower().strip():
                print("✅ You left the chat.")
                running = False
                break
        except:
            break
    client_socket.close()

# Start both threads
recv_thread = threading.Thread(target=recv_msg, daemon=True)
send_thread = threading.Thread(target=send_msg, daemon=True)

recv_thread.start()
send_thread.start()

recv_thread.join()
send_thread.join()

print("🔒 Connection closed.")
