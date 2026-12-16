import time
import os
import math
import subprocess
import signal
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

def calculate_entropy(file_path):
    try:
        with open(file_path, 'rb') as f:
            data = f.read()
        if not data:
            return 0.0
        entropy = 0
        for x in range(256):
            p_x = float(data.count(x)) / len(data)
            if p_x > 0:
                entropy += - p_x * math.log2(p_x)
        return entropy
    except Exception:
        return 0.0

class CanaryGuard(FileSystemEventHandler):
    def on_modified(self, event):
        if not event.is_directory:
            score = calculate_entropy(event.src_path)
            
            if score > 7.5:
                print(f"\n🚨 RANSOMWARE DETECTED! Entropy: {score:.2f}")
                print("⚔️ Engaging kill switch...")
                self.kill_process(event.src_path)

    def kill_process(self, file_path):
        try:
            lsof_output = subprocess.check_output(['lsof', '-t', file_path])
            pids = lsof_output.decode().strip().split('\n')
            
            for pid in pids:
                if pid:
                    print(f"🎯 Terminating malicious PID: {pid}")
                    os.kill(int(pid), signal.SIGKILL)
                    print("💀 Threat neutralized.")
                    
        except subprocess.CalledProcessError:
            print("⚠️ Could not find the process. It may have already closed.")
        except Exception as e:
            print(f"⚠️ Error during termination: {e}")

# Setup and Start
trap_folder = os.path.expanduser("~/Documents/Canary_Trap")

if not os.path.exists(trap_folder):
    print(f"Error: Could not find {trap_folder}.")
    exit()

event_handler = CanaryGuard()
observer = Observer()
observer.schedule(event_handler, trap_folder, recursive=False)

print(f"🛡️ Guard is armed and actively watching: {trap_folder}")
print("Press Ctrl+C to stop.")
observer.start()

try:
    while True:
        time.sleep(1) 
except KeyboardInterrupt:
    observer.stop()
    print("\nGuard going off duty.")

observer.join()