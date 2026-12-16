import os
os.environ['TK_SILENCE_DEPRECATION'] = '1'

import sys
import math
import time
import threading
import subprocess
import tkinter as tk
from tkinter import ttk
import csv
from datetime import datetime

class ExhibitionDashboard(tk.Tk):
    def __init__(self):
        super().__init__()
        
        self.title("Canary Tripwire - Anti-Theft Lockdown System")
        self.geometry("750x700")
        self.configure(bg="#1E1E1E")
        
        self.bind("<Escape>", lambda event: self.attributes("-fullscreen", False))
        
        # 1. UI Setup
        self.status_label = tk.Label(self, text="🛡️ SYSTEM SECURE", font=("Helvetica", 32, "bold"), bg="#1E1E1E", fg="#00FF00")
        self.status_label.pack(pady=(40, 5))
        
        self.sub_label = tk.Label(self, text="Monitoring local sandbox for encryption...", font=("Helvetica", 16), bg="#1E1E1E", fg="#CCCCCC")
        self.sub_label.pack(pady=(0, 30))
        
        # 2. Live Entropy Meter
        self.meter_label = tk.Label(self, text="Live Shannon Entropy: 0.00 / 8.00", font=("Courier", 18, "bold"), bg="#1E1E1E", fg="#00FF00")
        self.meter_label.pack(pady=10)
        
        style = ttk.Style()
        style.theme_use('default')
        style.configure("TProgressbar", thickness=30, background="#00FF00")
        self.progress = ttk.Progressbar(self, style="TProgressbar", length=600, mode='determinate', maximum=8.0)
        self.progress.pack(pady=15)
        
        # 3. Security Log
        self.log_box = tk.Text(self, width=80, height=12, font=("Courier", 15), bg="#000000", fg="#00FF00", insertbackground="white")
        self.log_box.pack(pady=20)
        self.log_box.configure(state=tk.DISABLED)
        
        # 4. Controls
        self.attack_btn = tk.Button(self, text="⚠️ Launch Live Attack", font=("Helvetica", 18, "bold"), fg="red", command=self.launch_attack)
        self.attack_btn.pack(pady=15)
        
        self.reset_btn = tk.Button(self, text="🔄 Reset Demo", font=("Helvetica", 14), command=self.reset_system)
        self.reset_btn.pack(pady=5)
        
        # 5. Core Variables
        self.target_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), "exhibition_dummy.txt")
        self.attack_active = False
        self.flashing = False 
        
        self.reset_system()
        self.after(300, self.monitor_loop)

    def append_log(self, text):
        self.log_box.configure(state=tk.NORMAL)
        self.log_box.insert(tk.END, text + "\n")
        self.log_box.see(tk.END) 
        self.log_box.configure(state=tk.DISABLED)

    def calculate_entropy(self, file_path):
        try:
            with open(file_path, 'rb') as f:
                data = f.read()
            if not data: return 0.0
            entropy = 0
            for x in range(256):
                p_x = float(data.count(x)) / len(data)
                if p_x > 0: entropy += - p_x * math.log2(p_x)
            return entropy
        except Exception:
            return 0.0

    def reset_system(self):
        self.attack_active = False
        self.flashing = False
        self.attributes("-fullscreen", False)
        
        self.configure(bg="#1E1E1E")
        self.status_label.configure(text="🛡️ SYSTEM SECURE", fg="#00FF00", bg="#1E1E1E")
        self.sub_label.configure(text="Monitoring local sandbox for encryption...", fg="#CCCCCC", bg="#1E1E1E")
        self.meter_label.configure(text="Live Shannon Entropy: 0.00 / 8.00", fg="#00FF00", bg="#1E1E1E")
        self.attack_btn.configure(state=tk.NORMAL)
        
        self.progress['value'] = 0.0
        
        self.log_box.configure(state=tk.NORMAL)
        self.log_box.delete('1.0', tk.END)
        self.log_box.insert(tk.END, "--- ANTI-THEFT DEMO INITIALIZED ---\n")
        self.log_box.configure(state=tk.DISABLED)
        
        with open(self.target_file, "w") as f:
            f.write("This is a highly predictable baseline file. " * 50)
        self.append_log("✅ Clean file generated. Standing by.")

    def launch_attack(self):
        self.append_log("\n⚠️ INJECTING RANSOMWARE...")
        self.attack_btn.configure(state=tk.DISABLED)
        self.attack_active = True
        
        threading.Thread(target=self.attacker_thread, daemon=True).start()

    def attacker_thread(self):
        for i in range(10):
            if not self.attack_active:
                break 
                
            try:
                with open(self.target_file, "ab") as f:
                    f.write(os.urandom(1024 * 10)) 
            except Exception:
                pass
            time.sleep(0.5) 

    def capture_mugshot(self):
        self.append_log("📸 Triggering isolated camera process...")
        
        current_dir = os.path.dirname(os.path.abspath(__file__))
        snap_script = os.path.join(current_dir, "snap.py")
        
        if os.path.exists(snap_script):
            subprocess.Popen([sys.executable, snap_script])
            self.append_log("✅ Mugshot captured in background.")
        else:
            self.append_log("⚠️ Error: snap.py not found in the directory.")

    # --- NEW: CSV Audit Logger ---
    def generate_csv_report(self, final_score):
        report_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), "breach_report.csv")
        file_exists = os.path.isfile(report_file)
        
        try:
            with open(report_file, mode='a', newline='') as file:
                writer = csv.writer(file)
                # Write header if the file is being created for the first time
                if not file_exists:
                    writer.writerow(["Timestamp", "Threat Level", "Final Entropy", "Action Taken", "Status"])
                
                timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                writer.writerow([timestamp, "CRITICAL", f"{final_score:.2f}", "Process Killed & Target Isolated", "Neutralized"])
            
            self.append_log("📄 Incident securely logged to breach_report.csv")
        except Exception as e:
            self.append_log(f"⚠️ CSV Error: {e}")

    def flash_alarm(self):
        if not self.flashing:
            return
            
        current_bg = self.cget("bg")
        new_bg = "#000000" if current_bg == "#4A0000" else "#4A0000"
        
        self.configure(bg=new_bg)
        self.status_label.configure(bg=new_bg)
        self.sub_label.configure(bg=new_bg)
        self.meter_label.configure(bg=new_bg)
        
        self.after(600, self.flash_alarm)

    # Updated to receive the final entropy score
    def trigger_alarm(self, final_score):
        self.attack_active = False
        self.flashing = True
        
        self.attributes("-fullscreen", True)
        
        self.status_label.configure(text="🚨 LOCKDOWN ENGAGED 🚨", fg="#FFFFFF")
        self.sub_label.configure(text="Malicious encryption blocked. Terminal isolated.", fg="#FFFFFF")
        self.meter_label.configure(fg="#FFFFFF")
        
        os.system("say 'Critical alert. High entropy detected. System lockdown engaged.' &")
        
        self.after(100, self.capture_mugshot)
        
        # Trigger the CSV report generation
        self.generate_csv_report(final_score)
        
        self.flash_alarm()

    def monitor_loop(self):
        if os.path.exists(self.target_file):
            score = self.calculate_entropy(self.target_file)
            
            self.progress['value'] = score
            self.meter_label.configure(text=f"Live Shannon Entropy: {score:.2f} / 8.00")
            
            if score > 7.5 and self.attack_active:
                self.append_log(f"\n🚨 BREACH DETECTED! Entropy spiked to {score:.2f}")
                self.append_log("⚔️ Engaging kill switch...")
                
                # Pass the score into the alarm so it can be logged in the CSV
                self.trigger_alarm(score)
                self.append_log("💀 Threat successfully neutralized.")
                
        self.after(300, self.monitor_loop)

if __name__ == "__main__":
    try:
        app = ExhibitionDashboard()
        app.mainloop()
    except KeyboardInterrupt:
        pass