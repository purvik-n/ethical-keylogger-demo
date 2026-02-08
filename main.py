
import sys
import os
import time
from src.keylogger import KeyLogger

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def print_banner():
    """
    Prints the ASCII banner and project title.
    """
    banner = r"""
     ____  _   _  ____  _   _    _    _     
    |  _ \| | | |/ ___|| | | |  / \  | |    
    | |_) | |_| | |  _ | |_| | / _ \ | |    
    |  __/|  _  | |_| ||  _  |/ ___ \| |___ 
    |_|   |_| |_|\____||_| |_/_/   \_\_____|
    
     _  _________  _        ___   ____  ____ _____ ____  
    | |/ / ____\ \/ /      / _ \ / ___|/ ___| ____|  _ \ 
    | ' /|  _|  \  /______| | | | |  _| |  _|  _| | |_) |
    | . \| |___ /  \______| |_| | |_| | |_| | |___|  _ < 
    |_|\_\_____/_/\_\      \___/ \____|\____|_____|_| \_\

    -----------------------------------------------------
    ETHICAL KEYLOGGER DEMONSTRATION | EDUCATIONAL USE ONLY
    -----------------------------------------------------
    """
    print(banner)

def print_warning():
    """
    Displays the mandatory ethical warning and disclaimer.
    """
    warning_text = """
    [!] CRITICAL ETHICAL WARNING [!]

    You are about to run a KEYLOGGER demonstration tool.
    This program creates a record of keystrokes pressed while running.

    -----------------------------------------------------------
    1. USE ONLY ON YOUR OWN COMPUTER.
    2. DO NOT USE ON ANY SYSTEM WITHOUT EXPLICIT PERMISSION.
    3. UNAUTHORIZED KEYLOGGING IS ILLEGAL AND UNETHICAL.
    4. THIS TOOL DOES NOT TRANSMIT DATA. ALL LOGS ARE LOCAL.
    -----------------------------------------------------------

    By proceeding, you agree to use this tool strictly for 
    educational purposes and accept full responsibility 
    for your actions.
    """
    print(warning_text)

def main():
    clear_screen()
    print_banner()
    print_warning()

    print("\nDo you consent to running this keylogger for educational purposes?")
    consent = input("Type 'YES' to proceed: ").strip()

    if consent != "YES":
        print("\n[X] Consent NOT granted. Exiting program immediately.")
        sys.exit(0)

    print("\n[+] Consent verified. Initializing logger...")
    time.sleep(1) # Simulate initialization

    log_directory = "logs"
    log_filename = "keylogs.txt"
    
    # Instantiate and start the logger
    logger = KeyLogger(log_dir=log_directory, filename=log_filename)
    
    try:
        logger.start()
    except KeyboardInterrupt:
        print("\n[!] Interrupted by user. Stopping...")
    except Exception as e:
        print(f"\n[!] An error occurred: {e}")
    finally:
        print("\n[=] Demonstration complete. Stay ethical.")

if __name__ == "__main__":
    main()
