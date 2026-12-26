import os
import sys

print("Working directory:", os.getcwd())
print("Module search paths:")

for path in sys.path:
    print(path)