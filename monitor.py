import psutil
import time
import os
from colorama import Fore, Style, init

init()

while True:

    os.system('cls')

    cpu_usage = psutil.cpu_percent(interval=1)

    memory = psutil.virtual_memory()
    memory_total = memory.total / (1024 ** 3)
    memory_used = memory.used / (1024 ** 3)
    memory_percent = memory.percent

    disk = psutil.disk_usage('/')
    disk_total = disk.total / (1024 ** 3)
    disk_used = disk.used / (1024 ** 3)
    disk_percent = disk.percent

    print(Fore.CYAN + "===== SYSTEM MONITOR =====" + Style.RESET_ALL)

    print(Fore.GREEN + f"\nCPU Usage: {cpu_usage} %" + Style.RESET_ALL)

    print(Fore.YELLOW + "\nMemory Information")
    print(f"Total Memory: {memory_total:.2f} GB")
    print(f"Used Memory: {memory_used:.2f} GB")
    print(f"Memory Usage: {memory_percent} %" + Style.RESET_ALL)

    print(Fore.YELLOW + "\nDisk Information")
    print(f"Total Disk: {disk_total:.2f} GB")
    print(f"Used Disk: {disk_used:.2f} GB")
    print(f"Disk Usage: {disk_percent} %" + Style.RESET_ALL)

    process_list = []

    for process in psutil.process_iter(['pid', 'name', 'cpu_percent']):
        try:
            name = process.info['name']
            cpu = process.info['cpu_percent']

            if name != "System Idle Process" and cpu > 0:
                process_list.append({
                    'pid': process.info['pid'],
                    'name': name,
                    'cpu_percent': cpu
                })
        except:
            pass

    process_list = sorted(process_list, key=lambda x: x['cpu_percent'], reverse=True)

    print(Fore.CYAN + "\nTop Processes")
    print("{:<10} {:<25} {:<10}".format("PID", "Process Name", "CPU%") + Style.RESET_ALL)

    for process in process_list[:10]:
        print("{:<10} {:<25} {:<10}".format(
            process['pid'],
            process['name'],
            process['cpu_percent']
        ))

    time.sleep(2)