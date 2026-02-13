from colorama import Fore, Style
from datetime import datetime

def timestamp():
    return datetime.now().strftime("%H:%M:%S")

def info(message):
    print(Fore.CYAN + f"[{timestamp()}] [INFO] {message}" + Style.RESET_ALL)

def success(message):
    print(Fore.GREEN + f"[{timestamp()}] [SUCCESS] {message}" + Style.RESET_ALL)

def warning(message):
    print(Fore.YELLOW + f"[{timestamp()}] [WARNING] {message}" + Style.RESET_ALL)

def error(message):
    print(Fore.RED + f"[{timestamp()}] [ERROR] {message}" + Style.RESET_ALL)
