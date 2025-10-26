# Program Name: Assignment4_ProgramB.py
# Course: IT3883/Section XXX
# Student Name: Quin Costales
# Assignment Number: Lab4
# Due Date: 10/26/2025


import socket

HOST = "127.0.0.1"
PORT = 45007

def recv_until_newline(conn: socket.socket) -> str:
    """Receive bytes from the connection until a newline is encountered.

    Args:
        conn: Connected socket from accept().

    Returns:
        The decoded string (without the trailing newline).
    """
    buffer = bytearray()
    while True:
        data = conn.recv(4096)
        if not data:

            break
        buffer.extend(data)

        if b"\n" in buffer:
            break

    if b"\n" in buffer:
        message_bytes = buffer.split(b"\n", 1)[0]
    else:
        message_bytes = bytes(buffer)

    return message_bytes.decode("utf-8", errors="replace")

def handle_client(conn: socket.socket, addr):
    """Handle a single client connection: read, process, respond."""
    try:
        print(f"[INFO] Connected by {addr}")
        incoming = recv_until_newline(conn)
        print(f"[DEBUG] Received: {incoming!r}")

        outgoing = incoming.upper()

        conn.sendall(outgoing.encode("utf-8"))
        print(f"[DEBUG] Sent: {outgoing!r}")
    except Exception as e:
        print(f"[ERROR] Exception while handling client {addr}: {e}")
    finally:
        conn.close()
        print(f"[INFO] Connection with {addr} closed.")

def main():
    """Main server loop: bind, listen, accept clients one-by-one."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_sock:

        server_sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server_sock.bind((HOST, PORT))
        server_sock.listen(1)
        print(f"[READY] Program B listening on {HOST}:{PORT} ... Ctrl+C to stop.")
        try:
            while True:
                conn, addr = server_sock.accept()
                handle_client(conn, addr)
        except KeyboardInterrupt:
            print("\n[EXIT] Server shutting down. Goodbye!")
        except Exception as e:
            print(f"[ERROR] Server error: {e}")

if __name__ == "__main__":
    main()
