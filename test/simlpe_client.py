import socket
import json
import time
import sys
import os

# Add parent directory to Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from control import control_relay
class GenericDevice:
    HOST = "127.0.0.1"  # <-- Server IP (change to the server machine's IP)
    PORT = 65432

    def __init__(self, device_name, num_hints, num_nodes):
        self.device_info = {
            "device_name": device_name,
            "num_hints": num_hints,
            "num_nodes": num_nodes,
            "status": "inactive",
            "config": {
                "status": {
                    "type": "select",
                    "options": ["OPEN", "CLOSE"]
                }
            }
        }

    # ---- Device State Control ----
    def start(self, config):
        index = config.get("index")
        status = config.get("status")
        if index is not None and status is not None:
            print(f"[DEVICE] Controlling relay {index} -> {status}")
            control_relay(index, status)
            self.device_info["status"] = "completed"

    def reset(self):
        print("[DEVICE] Resetting...")
        self.device_info["status"] = "inactive"

    def finish(self):
        print("[DEVICE] Finishing...")
        self.device_info["status"] = "finished"

    # ---- Main Loop ----
    def connect(self):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            print(f"[DEVICE] Connecting to server {self.HOST}:{self.PORT}...")
            s.connect((self.HOST, self.PORT))
            print("[DEVICE] Connected!")

            while True:
                data = s.recv(1024)
                if not data:
                    print("[DEVICE] Connection closed by server.")
                    break
                try:
                    command = json.loads(data.decode())
                    print(f"[DEVICE] Received command: {command}")
                    self.execute_command(command["command"], command.get("config", {}))
                except json.JSONDecodeError:
                    print("[DEVICE] Invalid JSON received.")
                time.sleep(0.5)

    def execute_command(self, cmd, config):
        if cmd == "start":
            self.start(config)
        elif cmd == "reset":
            self.reset()
        elif cmd == "finish":
            self.finish()
        else:
            print(f"[DEVICE] Unknown command: {cmd}")
        self.device_info["last_command"] = cmd


if __name__ == "__main__":
    DEVICE_NAME = "Relay"
    N_HINTS = 0
    N_NODES = 8
    device = GenericDevice(DEVICE_NAME, N_HINTS, N_NODES)
    device.connect()
