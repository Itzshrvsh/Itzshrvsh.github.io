import time
import os
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from generator import process_new_apk

APK_DIR = "apks"

class ApkHandler(FileSystemEventHandler):
    def on_created(self, event):
        if not event.is_directory and event.src_path.endswith(".apk"):
            filename = os.path.basename(event.src_path)
            # Give it a tiny bit of time to ensure the file is fully copied or written
            time.sleep(1)
            process_new_apk(filename)

if __name__ == "__main__":
    if not os.path.exists(APK_DIR):
        os.makedirs(APK_DIR)
    
    event_handler = ApkHandler()
    observer = Observer()
    observer.schedule(event_handler, APK_DIR, recursive=False)
    
    print(f"Watching for new APK files in '{APK_DIR}'...")
    observer.start()
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()
