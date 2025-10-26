# Program Name: Assignment4_ProgramA.py
# Course: IT3883/Section XXX
# Student Name: Quin Costales
# Assignment Number: Lab4h
# Due Date: 10/26/2025


import socket
HOST = "127.0.0.1"
PORT = 45007

def send_and_receive(user_text: str) -> str:
    """Connect to Program B, send user_text, and return the response.

    Args:
        user_text: The string to send to Program B.

    Returns:
        The response string from Program B.
    """

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:

        sock.connect((HOST, PORT))

        data_out = (user_text + "\n").encode("utf-8")
        sock.sendall(data_out)

        chunks = []
        while True:
            chunk = sock.recv(4096)
            if not chunk:
                break
            chunks.append(chunk)


    return b"".join(chunks).decode("utf-8", errors="replace")
def main():
    """Main function: prompt user, send to Program B, print response."""
    try:
        user_text = input("Enter a string to send to Program B: ")
        response = send_and_receive(user_text)
        print(f"Received from Program B: {response}")
    except ConnectionRefusedError:
        print("Error: Could not connect to Program B. Is the server running and is HOST/PORT correct?")
    except Exception as e:
        print(f"Unexpected error: {e}")

if __name__ == "__main__":
    main()
