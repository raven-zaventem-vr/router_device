from gpiozero import Button
from time import sleep
SHELF_PINS = [17, 27, 22, 5, 6, 13, 19, 26,
               18, 23, 24, 25, 12, 16, 20]
ingredients = [Button(pin) for pin in SHELF_PINS]

def read(ingredients=ingredients):
    """
    Reads the state of all relays.
    Returns a list of boolean values representing the state of each relay.
    """
    return [i+1 for i in range(15) if ingredients[i].is_pressed]

def main(items, time=None):
    """
    Controls a specific relay.
    index: 0-7
    state: True (ON), False (OFF)
    """
    if time is None:
        time = True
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
        print(read(ingredients=ingredients))
        sleep(1)
