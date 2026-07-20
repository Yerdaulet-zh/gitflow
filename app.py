import platform
import os

def get_system_info():
    cpus = os.cpu_count() or 1  # Fallback to 1 if cpu_count is undetermined
    return {
        "os": platform.system(),
        "release": platform.release(),
        "cpus": cpus,
    }

if __name__ == "__main__":
    info = get_system_info()
    print("=== System Metrics ===")
    for key, value in info.items():
        print(f"{key.upper()}: {value}")
