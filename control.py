from gpiozero import LED
from time import sleep
RELAY_PINS = [18, 23, 24, 25, 12, 16, 20, 21]
relays = [LED(pin,active_high=False, initial_value=False) for pin in RELAY_PINS]

def control_relay(index, state):
    """
    Controls a specific relay.
    index: 0-7
    state: True (ON), False (OFF)
    """
    
    if 0 <= index < len(RELAY_PINS):

        if state == "OPEN":
            relays[index].on()   # Active HIGH (default)
            print(f"Relay {index+1} ON")
        elif state == "CLOSE":
            relays[index].off()
            print(f"Relay {index+1} OFF")
        else:
            print("Invalid relay state")    
    else:
        print("Invalid relay index")

def all_relays_on():
    for i in range(7):
        control_relay(i,"OPEN")
        print(f"Relay {i+1} ON")

def all_relays_off():
    for i in range(7):
        control_relay(i,"CLOSE")
        print(f"Relay {i+1} OFF")

if __name__ == "__main__":
    try:
        print("Turning ON Relay 1...")
        control_relay(0, "OPEN")
        sleep(2)

        print("Turning ON Relay 2...")
        control_relay(1, "OPEN")
        sleep(2)

        print("Turning OFF Relay 3...")
        control_relay(2, "CLOSE")
        sleep(2)
        
        print("Turning ON Relay 4...")
        control_relay(3, "OPEN")
        sleep(2)

        print("Turning ON Relay 5...")
        control_relay(4, "OPEN")
        sleep(2)

        print("Turning OFF Relay 6...")
        control_relay(5, "CLOSE")
        sleep(2)
        
        print("Turning ON Relay 7...")
        control_relay(6, "OPEN")
        sleep(2)

        print("Turning OFF Relay 8...")
        control_relay(7, "CLOSE")
        sleep(2)

        print("Turning OFF all relays...")
        all_relays_off()

    except KeyboardInterrupt:
        print("Program interrupted by user.")
        all_relays_off()
