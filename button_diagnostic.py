# ═══════════════════════════════════════════════════════════════
# BUTTON DIAGNOSTIC SCRIPT microython targeting PI Pico2040
# ═══════════════════════════════════════════════════════════════
# Run this ALONE on your Pico to confirm what each button pin is doing.
# Watch the serial output (Thonny Shell / PuTTY) and press each button.
# This bypasses all debounce logic and reads pins directly.
# ═══════════════════════════════════════════════════════════════

from machine import Pin
import time

print("=" * 50)
print("BUTTON DIAGNOSTIC")
print("Press each button and watch output")
print("CTRL+C to stop")
print("=" * 50)

# Direct pin reads - same pins as incubator code
btn_start   = Pin(2, Pin.IN, Pin.PULL_DOWN)
btn_stop    = Pin(3, Pin.IN, Pin.PULL_UP)
btn_logging = Pin(4, Pin.IN, Pin.PULL_UP)
btn_mode    = Pin(7, Pin.IN, Pin.PULL_UP)

# Print initial states
print(f"\nInitial pin states (1=idle/high, 0=pressed/low):")
print(f"  START  (GP2): {btn_start.value()}")
print(f"  STOP   (GP3): {btn_stop.value()}")
print(f"  LOGGING(GP4): {btn_logging.value()}")
print(f"  MODE   (GP7): {btn_mode.value()}")
print()

prev = {
    'start':   btn_start.value(),
    'stop':    btn_stop.value(),
    'logging': btn_logging.value(),
    'mode':    btn_mode.value(),
}

pins = {
    'start':   btn_start,
    'stop':    btn_stop,
    'logging': btn_logging,
    'mode':    btn_mode,
}

print("Waiting for presses (watching for 1->0 transitions)...\n")

while True:
    for name, pin in pins.items():
        val = pin.value()
        if val != prev[name]:
            t = time.ticks_ms()
            if val == 0:
                print(f"[t={t}ms] {name.upper():8s} PRESSED  (pin reads {val})")
            else:
                print(f"[t={t}ms] {name.upper():8s} RELEASED (pin reads {val})")
            prev[name] = val
    time.sleep_ms(5)