import tkinter as tk
from tkinter import messagebox
import pyautogui
import time

# --- FUNCTIONS ---
def start_typing():
    # Text box se data lena
    input_text = text_area.get("1.0", tk.END).strip()
    
    if not input_text:
        messagebox.showwarning("Khali Hai!", "Pehle kuch text toh paste karo bhai!")
        return

    # Countdown window
    status_label.config(text="Taiyar ho jao! 5 Seconds...", fg="#FFD700") # Yellow text
    root.update()
    
    time.sleep(5)
    
    # Auto typing
    status_label.config(text="Abhi typing ho rahi hai...", fg="#FFFFFF")
    root.update()
    
    pyautogui.write(input_text, interval=0.05)
    
    status_label.config(text="Kaam Ho Gaya! ✅", fg="#00FF00")
    messagebox.showinfo("Success", "Aapka text auto-type ho gaya hai.")

# --- UI SETUP ---
root = tk.Tk()
root.title("Bodhgaya Auto-Typer AI")
root.geometry("450x550")

# Colorful Background (Halka Blue/Cyan look)
root.configure(bg="#2C3E50") 

# Title
title = tk.Label(root, text="Bodhgaya Auto-Typer AI", font=("Arial", 18, "bold"), 
                 bg="#2C3E50", fg="#ECF0F1")
title.pack(pady=20)

# Instruction
instr = tk.Label(root, text="Apna Text Yahan Paste Karein:", 
                 bg="#2C3E50", fg="#BDC3C7", font=("Arial", 10))
instr.pack()

# Text Area (Jahan paste karenge)
text_area = tk.Text(root, height=12, width=45, font=("Arial", 11), 
                    bg="#ECF0F1", fg="#2C3E50", relief="flat")
text_area.pack(pady=10, padx=20)

# Status Label
status_label = tk.Label(root, text="Ready to start...", 
                        bg="#2C3E50", fg="#BDC3C7", font=("Arial", 10, "italic"))
status_label.pack(pady=5)

# Style Button (Green Button)
btn_start = tk.Button(root, text="START AUTO-TYPE", command=start_typing, 
                      bg="#27AE60", fg="white", font=("Arial", 12, "bold"), 
                      padx=30, pady=12, bd=0, cursor="hand2")
btn_start.pack(pady=20)

root.mainloop()
