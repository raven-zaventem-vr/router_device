from gpiozero import Button
from time import sleep
ROUTER_PINS = [21]
ports = [Button(pin) for pin in ROUTER_PINS]

def read(ports=ports):
    """
    Reads the state of all relays.
    Returns a list of boolean values representing the state of each relay.
    """
    return [i+1 for i in range(len(ports)) if ports[i].is_pressed]

def main(time=None, items=[1]):
    """
    Controls a specific relay.
    index: 0-7
    state: True (ON), False (OFF)
    """
    if time is None:
        time = True
    else: time = int(time)
    result = False
    while time:
        selected_items = read()
        if selected_items == items:
            result = True
            break
        sleep(1)
        if type(time) is int:
            time -= 1
            if time == 0:
                break
    return result

if __name__ == "__main__":
    while True:
        print(read(ports=ports))
        sleep(1)
