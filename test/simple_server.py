import socket
import json

HOST = "0.0.0.0"   # Listen on all interfaces
PORT = 65432       # Must match device PORT

def run_server():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((HOST, PORT))
        s.listen(1)
        print(f"Server listening on {HOST}:{PORT} ...")

        conn, addr = s.accept()
        print(f"Device connected from {addr}")

        with conn:
            while True:
                try:
                    # Ask user which LED to control
                    led_id = input("Enter LED ID (number) or 'q' to quit: ")
                    if led_id.lower() == "q":
                        print("Exiting server.")
                        break

                    status = input("Enter status (OPEN/CLOSE): ").upper()
                    if status not in ["OPEN", "CLOSE"]:
                        print("Invalid status, use OPEN or CLOSE.")
                        continue

                    # Build JSON command
                    command = {
                        "command": "start",
                        "node_id": int(led_id),
                        "config": {
                            "index": int(led_id),
                            "status": status
                        }
                    }

                    # Send to device
                    data = json.dumps(command).encode()
                    conn.sendall(data)
                    print(f"Sent command: {command}")

                except Exception as e:
                    print("Error:", e)
                    break

if __name__ == "__main__":
    run_server()
