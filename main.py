import os
import platform
import shutil
import psutil
def show_system_info(): # Show System Information
    print("\n===== SYSTEM INFORMATION =====")
    print("Operating System :", platform.system())
    print("Python Version   :", platform.python_version())
    print("Machine Name     :", platform.node())
    print("Processor        :", platform.processor())
def show_disk_usage(): # Show Disk Usage
    disk = shutil.disk_usage("/")
    print("\n===== DISK USAGE =====")
    print("Total Space :", round(disk.total / (1024**3), 2), "GB")
    print("Used Space  :", round(disk.used / (1024**3), 2), "GB")
    print("Free Space  :", round(disk.free / (1024**3), 2), "GB")
def show_memory_usage():# Show Memory Usage
    memory = psutil.virtual_memory()
    print("\n===== MEMORY USAGE =====")
    print("Total Memory     :", round(memory.total / (1024**3), 2), "GB")
    print("Available Memory :", round(memory.available / (1024**3), 2), "GB")
    print("Used Memory      :", round(memory.used / (1024**3), 2), "GB")
    print("Memory Usage     :", memory.percent, "%")
def show_cpu_usage(): # Show CPU Usage
    print("\n===== CPU USAGE =====")
    print("CPU Usage :", psutil.cpu_percent(interval=1), "%")
def show_current_directory(): # Show Current Directory
    print("\n===== CURRENT DIRECTORY =====")
    print(os.getcwd())
def list_files(): # List Files
    print("\n===== FILES IN CURRENT DIRECTORY =====")
    files = os.listdir()
    for file in files:
        print(file)
while True:# Main Menu
    print("\n====================================")
    print(" ADAPTIVE CLI SYSTEM DIAGNOSTICS ")
    print("====================================")
    print("1. Show System Information")
    print("2. Show Disk Usage")
    print("3. Show Memory Usage")
    print("4. Show CPU Usage")
    print("5. Show Current Directory")
    print("6. List Files")
    print("7. Exit")
    choice = input("\nEnter your choice: ")
    if choice == "1":
        show_system_info()
    elif choice == "2":
        show_disk_usage()
    elif choice == "3":
        show_memory_usage()
    elif choice == "4":
        show_cpu_usage()
    elif choice == "5":
        show_current_directory()
    elif choice == "6":
        list_files()
    elif choice == "7":
        print("\nThank You! Exiting the program...")
        break
    else:
        print("\nInvalid Choice! Please try again.")