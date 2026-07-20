import pydirectinput
import mido

pydirectinput.PAUSE=0

keymap = "0123456789abcdef"

def sendByte(b):
    key1 = keymap[b >> 4]
    key2 = keymap[b & 0xf]
    
    pydirectinput.keyDown(key1)
    pydirectinput.keyUp(key1)
    pydirectinput.keyDown(key2)
    pydirectinput.keyUp(key2)

devices = mido.get_input_names()

print("Devices:")

for i in range(len(devices)):
    print(f"{i}: {devices[i]}")

device = (input("Choose a device (default 0): ") or "0").strip()

try:
    device = int(device)
except ValueError:
    device = 0

device = devices[device]

port = mido.open_input(device)

for msg in port:
    raw = msg.bytes()
    if raw[0] & 0xF0 == 0xF0 and raw[0] & 0xF != 0xF:
        continue

    for b in raw:
        sendByte(b)
    pydirectinput.keyDown('g')
    pydirectinput.keyUp('g')
    
    print(raw)
