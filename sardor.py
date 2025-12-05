import psutil
import time
import os

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def show_stats():
    clear()
    print("=== SYSTEM RESOURCE MONITOR (sardor.py) ===\n")

    cpu = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory().percent
    disk = psutil.disk_usage('/').percent

    print(f"CPU Usage:  {cpu}%")
    print(f"RAM Usage:  {ram}%")
    print(f"Disk Usage: {disk}%")

    print("\nPress CTRL + C to stop monitoring.")

if __name__ == "__main__":
    try:
        while True:
            show_stats()
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nMonitoring stopped.")
