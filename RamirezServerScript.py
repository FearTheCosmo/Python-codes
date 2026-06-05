import socket


HOST = "127.0.0.1"  # Localhost
PORT = 5000         # Port the server listens on


def shutdown_socket(sock):
    """
    Safely shuts down and closes a socket.
    shutdown() stops sending and receiving.
    close() releases the socket resource.
    """
    try:
        sock.shutdown(socket.SHUT_RDWR)
    except OSError:
        # This happens if the socket is already closed or not connected
        pass
    finally:
        sock.close()


def start_server():
    """
    Starts a basic TCP server that listens for a client,
    receives a message, sends a response, and shuts down properly.
    """

    server_socket = None

    try:
        # Create a TCP socket using IPv4
        server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

        # Allows the port to be reused quickly after stopping the server
        server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

        # Bind the socket to the host and port
        server_socket.bind((HOST, PORT))

        # Listen for incoming connections
        server_socket.listen(1)
        print(f"Server listening on {HOST}:{PORT}...")

        # Accept one client connection
        connection, client_address = server_socket.accept()
        print(f"Connected by {client_address}")

        try:
            # Receive data from the client
            data = connection.recv(1024)

            if not data:
                print("Client disconnected without sending data.")
                return

            message = data.decode("utf-8")
            print(f"Client says: {message}")

            # Send response back to the client
            response = "Hello from the server. Message received!"
            connection.sendall(response.encode("utf-8"))

        finally:
            print("Closing client connection...")
            shutdown_socket(connection)

    except KeyboardInterrupt:
        print("\nServer stopped by user.")

    except socket.error as error:
        print(f"Socket error occurred: {error}")

    except Exception as error:
        print(f"Unexpected error occurred: {error}")

    finally:
        if server_socket:
            print("Shutting down server socket...")
            shutdown_socket(server_socket)

        print("Server shutdown complete.")


if __name__ == "__main__":
    start_server()