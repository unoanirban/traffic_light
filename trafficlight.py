from microbit import *
import neopixel

# Initialize 3 NeoPixels connected to pin0
np = neopixel.NeoPixel(pin0, 3)

# Define RGB colors (reduced brightness to protect the micro:bit)
RED = (60, 0, 0)
YELLOW = (60, 30, 0)
GREEN = (0, 60, 0)
OFF = (0, 0, 0)

while True:
    # 1. Green light ON (LED index 2)
    np.clear()
    np[2] = GREEN
    np.show()
    sleep(4000)  # Wait 4 seconds

    # 2. Yellow light ON (LED index 1)
    np.clear()
    np[1] = YELLOW
    np.show()
    sleep(1500)  # Wait 1.5 seconds

    # 3. Red light ON (LED index 0)
    np.clear()
    np[0] = RED
    np.show()
    sleep(4000)  # Wait 4 seconds
