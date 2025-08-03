import os
from send2trash import send2trash

desktop_path = os.path.join(os.path.expanduser("~"), "Desktop")

with os.scandir(desktop_path) as entries:
    for entry in entries:
        if entry.name.startswith("Screenshot") and entry.is_file():
            send2trash(entry.path)
            print(f"Moved to Trash: {entry.name}")
       