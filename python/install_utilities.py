
import sys                                                    #  
import os                                                     #
import errno
import shutil
from pathlib import Path

def copy_file(source, dest_dir):
    """Copy a file into an existing directory, returning 0 or an errno code."""
    source = Path(source)
    dest_dir = Path(dest_dir)
    try:
        if not source.is_file():
            return errno.EISDIR if source.is_dir() else errno.ENOENT
        if not dest_dir.is_dir():
            return errno.ENOTDIR if dest_dir.exists() else errno.ENOENT

        target = dest_dir / source.name
        if target.is_dir():
            return errno.EISDIR
        if target.exists() and source.samefile(target):
            return errno.EINVAL
        shutil.copy2(source, target)
        return 0
    except shutil.SameFileError:
        return errno.EINVAL
    except OSError as e:
        return e.errno or errno.EIO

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


import subprocess
from pathlib import Path

def CloneRepository(url, path):
    path = Path(path)

    try:
        path.parent.mkdir(parents=True, exist_ok=True)

        result = subprocess.run([
            "git", "clone", "--depth", "1",
            url, str(path)
        ])

        return result.returncode

    except OSError as e:
        return e.errno
