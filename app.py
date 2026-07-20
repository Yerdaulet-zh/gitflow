import platform
import os

def get_system_info():
    return {
        "os": platform.system(),
        "release": platform.release(),
        "cpus": os.cpu_count(),
    }

if __name__ == "__main__":
    info = get_system_info()
    print("=== System Metrics ===")
    for key, value in info.items():
        print(f"{key.upper()}: {value}")
