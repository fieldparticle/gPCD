
import sys                                                    #  
import os                                                     #
from pathlib import Path

def create_data_dir(new_path):
    if not os.path.exists(new_path):
        print(f"Error: Data Path '{new_path}' does not exist.")
    try:
        new_path.mkdir(parents=True, exist_ok=True)
        errorCode = 0

    except OSError as e:
        errorCode = e.errno
        print(f"Error code: {e.errno}")
        print(f"Windows error code: {e.winerror}")
        print(f"Error message: {e.strerror}")