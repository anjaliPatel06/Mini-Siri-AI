import tkinter as tk
import threading
from main import listen, ask_llm, speak

running = False

# =====================
# MAIN LISTEN LOOP
# =====================
def siri_loop():
    global running

    while running:
        user_text = listen()

        if not user_text:
            continue

        chat_box.insert(tk.END, f"You: {user_text}\n")

        answer = ask_llm(user_text)

        chat_box.insert(tk.END, f"Siri: {answer}\n\n")
        chat_box.see(tk.END)

        speak(answer)

# =====================
# START BUTTON
# =====================
def start_siri():
    global running

    if not running:
        running = True
        status_label.config(text="🟢 Listening...")
        threading.Thread(target=siri_loop, daemon=True).start()

# =====================
# STOP BUTTON
# =====================
def stop_siri():
    global running
    running = False
    status_label.config(text="🔴 Stopped")

# =====================
# GUI DESIGN
# =====================
root = tk.Tk()
root.title("Mini Siri")
root.geometry("500x500")
root.config(bg="#1e1e1e")

title = tk.Label(root, text="Mini Siri", font=("Arial", 20, "bold"),
                 fg="white", bg="#1e1e1e")
title.pack(pady=10)

status_label = tk.Label(root, text="🔴 Stopped",
                        font=("Arial", 12),
                        fg="lightgreen",
                        bg="#1e1e1e")
status_label.pack()

chat_box = tk.Text(root, height=18, width=55,
                   bg="#2b2b2b", fg="white",
                   font=("Consolas", 11))
chat_box.pack(pady=15)

start_btn = tk.Button(root, text="▶ Start",
                      font=("Arial", 12, "bold"),
                      bg="#4CAF50", fg="white",
                      width=12, command=start_siri)
start_btn.pack(side=tk.LEFT, padx=50, pady=10)

stop_btn = tk.Button(root, text="■ Stop",
                     font=("Arial", 12, "bold"),
                     bg="#f44336", fg="white",
                     width=12, command=stop_siri)
stop_btn.pack(side=tk.RIGHT, padx=50, pady=10)

root.mainloop()
