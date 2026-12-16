import os
import time

def simulate_attack(target_file):
    pid = os.getpid()
    print(f"🦹 Robber started with PID: {pid}")
    print(f"Target acquired: {target_file}")
    
    try:
        with open(target_file, 'ab') as f:
            print("Beginning high-entropy encryption simulation...")
            
            # Write 5 chunks of highly random data
            for i in range(5):
                junk_data = os.urandom(1024 * 50) # 50 KB chunks
                f.write(junk_data)
                
                # Flush forces macOS to write to the SSD immediately
                f.flush() 
                print(f"Chunk {i+1}/5 encrypted...")
                
                # Pause for 2 seconds between chunks
                time.sleep(2)
                
        print("Mission accomplished. File destroyed.")
        
    except Exception as e:
        print(f"Error during simulation: {e}")

# Point the robber at the exact dummy file
canary_target = os.path.expanduser("~/Documents/Canary_Trap/dummy_data.txt")

if not os.path.exists(canary_target):
    print("Cannot find the target file! Make sure the Guard setup is correct.")
else:
    simulate_attack(canary_target)