import time
import os

TOTAL_DURATION = 32400
TOTAL_SIZE_GB = 96

spinner = ["|", "/", "-", "\\"]
bar_length = 30

GREEN = "\033[92m"
RED = "\033[91m"
RESET = "\033[0m"

start_time = time.time()

while True:
    elapsed = time.time() - start_time
    percent = (elapsed / TOTAL_DURATION) * 100
    recovered_gb = (elapsed / TOTAL_DURATION) * TOTAL_SIZE_GB

    if percent >= 0.02:
        os.system("cls" if os.name == "nt" else "clear")
        print(RED + "┌────────────────────────────────────────────┐")
        print("│ ❌ Process Cancelled                       │")
        print("│ Reason: Storage Full                      │")
        print(f"│ Progress Stopped at {percent:5.2f}%           │")
        print("└────────────────────────────────────────────┘" + RESET)
        break

    filled = int(bar_length * percent // 100)
    bar = "█" * filled + " " * (bar_length - filled)

    spin_char = spinner[int(elapsed) % len(spinner)]

    os.system("cls" if os.name == "nt" else "clear")

    print(GREEN + "┌────────────────────────────────────────────┐")
    print(f"│ Seerat Data Recovering {spin_char}        │")
    print(f"│ [{bar}] {percent:5.2f}%                   │")
    print(f"│ {recovered_gb:5.2f}/{TOTAL_SIZE_GB} GB                │")
    print("└────────────────────────────────────────────┘" + RESET)

    time.sleep(0.2)
