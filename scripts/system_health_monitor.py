
import psutil
import time
from datetime import datetime

# Thresholds
CPU_THRESHOLD = 80
MEMORY_THRESHOLD = 80
DISK_THRESHOLD = 80


def check_system_health():
    print("\n" + "=" * 55)
    print("          SYSTEM HEALTH MONITOR")
    print("=" * 55)

    # Current timestamp
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"Timestamp: {current_time}")

    # CPU utilization
    cpu_usage = psutil.cpu_percent(interval=1)

    # Memory utilization
    memory = psutil.virtual_memory()
    memory_usage = memory.percent

    # Disk utilization
    disk = psutil.disk_usage("/")
    disk_usage = disk.percent

    print("\nSYSTEM RESOURCE USAGE")
    print("-" * 55)
    print(f"CPU Usage:    {cpu_usage}%")
    print(f"Memory Usage: {memory_usage}%")
    print(f"Disk Usage:   {disk_usage}%")

    # Check thresholds
    print("\nHEALTH ALERTS")
    print("-" * 55)

    if cpu_usage > CPU_THRESHOLD:
        print("WARNING: High CPU utilization!")
    else:
        print("CPU status: NORMAL")

    if memory_usage > MEMORY_THRESHOLD:
        print("WARNING: High memory utilization!")
    else:
        print("Memory status: NORMAL")

    if disk_usage > DISK_THRESHOLD:
        print("WARNING: High disk utilization!")
    else:
        print("Disk status: NORMAL")

    # Display top 5 processes by memory usage
    print("\nTOP 5 MEMORY-CONSUMING PROCESSES")
    print("-" * 55)

    processes = []

    for process in psutil.process_iter(
        ["pid", "name", "memory_percent"]
    ):
        try:
            processes.append(process.info)
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    top_processes = sorted(
        processes,
        key=lambda process: process["memory_percent"] or 0,
        reverse=True
    )[:5]

    for process in top_processes:
        print(
            f"PID: {process['pid']:<8} "
            f"Name: {process['name']:<20} "
            f"Memory: {process['memory_percent']:.2f}%"
        )


if __name__ == "__main__":
    check_system_health()
