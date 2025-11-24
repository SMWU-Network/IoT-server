import threading

from app.services.event_service import send_event

def keyboard_listener():
    print("Waiting for keyboard input... (f = Fall, r = Risk, q = Quit)")
    
    while True:
        key = input().strip().lower()

        if key == 'f':
            send_event("FALL")
        elif key == 'r':
            send_event("RISK")
        elif key == 'q':
            print("[X] Exiting keyboard listener.")
            break
        else:
            print("[X] Invalid input type. (f or r or q)")
