import socket


HOST = "127.0.0.1"  # Server address
PORT = 5000         # Server port


def shutdown_socket(sock):
    """
    Safely shuts down and closes a socket.
    shutdown() stops communication.
    close() releases the socket resource.
    """
    try:
        sock.shutdown(socket.SHUT_RDWR)
    except OSError:
        # This happens if the socket is already closed or not connected
        pass
    finally:
        sock.close()


def start_client():
    """
    Starts a basic TCP client that connects to the server,
    sends a message, receives a response, and shuts down properly.
    """

    client_socket = None

    try:
        # Create a TCP socket using IPv4
        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

        # Connect to the server
        client_socket.connect((HOST, PORT))
        print(f"Connected to server at {HOST}:{PORT}")

        # Send a message to the server
        message = "Hello from the client!"
        client_socket.sendall(message.encode("utf-8"))

        # Receive response from the server
        data = client_socket.recv(1024)

        if not data:
            print("Server closed the connection without responding.")
            return

        response = data.decode("utf-8")
        print(f"Server says: {response}")

    except ConnectionRefusedError:
        print("Connection failed. Make sure the server is running first.")

    except KeyboardInterrupt:
        print("\nClient stopped by user.")

    except socket.error as error:
        print(f"Socket error occurred: {error}")

    except Exception as error:
        print(f"Unexpected error occurred: {error}")

    finally:
        if client_socket:
            print("Closing client socket...")
            shutdown_socket(client_socket)

        print("Client shutdown complete.")


if __name__ == "__main__":
    start_client()