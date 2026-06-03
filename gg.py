import tkinter as tk
import random

CHOICES = ["Rock", "Paper", "Scissors"]
BEATS = {"Rock": "Scissors", "Paper": "Rock", "Scissors": "Paper"}
ICONS = {"Rock": "✊", "Paper": "✋", "Scissors": "✌"}

scores = {"You": 0, "Computer": 0, "Ties": 0}

def play(user_choice):
    cpu_choice = random.choice(CHOICES)

    you_label.config(text=f"{ICONS[user_choice]}  {user_choice}")
    cpu_label.config(text=f"{ICONS[cpu_choice]}  {cpu_choice}")

    if user_choice == cpu_choice:
        result = "It's a tie!"
        color = "orange"
        scores["Ties"] += 1
    elif BEATS[user_choice] == cpu_choice:
        result = "You win!"
        color = "green"
        scores["You"] += 1
    else:
        result = "Computer wins!"
        color = "red"
        scores["Computer"] += 1

    result_label.config(text=result, fg=color)
    score_label.config(
        text=f"You: {scores['You']}   Ties: {scores['Ties']}   Computer: {scores['Computer']}"
    )

def reset():
    scores["You"] = scores["Computer"] = scores["Ties"] = 0
    you_label.config(text="—")
    cpu_label.config(text="—")
    result_label.config(text="Choose to play!", fg="black")
    score_label.config(text="You: 0   Ties: 0   Computer: 0")

root = tk.Tk()
root.title("Rock Paper Scissors")
root.geometry("420x380")
root.resizable(False, False)

tk.Label(root, text="Rock  Paper  Scissors", font=("Helvetica", 16, "bold")).pack(pady=(18, 4))

score_label = tk.Label(root, text="You: 0   Ties: 0   Computer: 0", font=("Helvetica", 11), fg="gray")
score_label.pack(pady=(0, 10))

arena = tk.Frame(root)
arena.pack(pady=4)
tk.Label(arena, text="You", font=("Helvetica", 10), fg="gray").grid(row=0, column=0, padx=30)
tk.Label(arena, text="Computer", font=("Helvetica", 10), fg="gray").grid(row=0, column=2, padx=30)
you_label = tk.Label(arena, text="—", font=("Helvetica", 22))
you_label.grid(row=1, column=0, padx=30)
tk.Label(arena, text="vs", font=("Helvetica", 14), fg="gray").grid(row=1, column=1)
cpu_label = tk.Label(arena, text="—", font=("Helvetica", 22))
cpu_label.grid(row=1, column=2, padx=30)

result_label = tk.Label(root, text="Choose to play!", font=("Helvetica", 13, "bold"), fg="black")
result_label.pack(pady=12)

btn_frame = tk.Frame(root)
btn_frame.pack(pady=4)
for choice in CHOICES:
    tk.Button(
        btn_frame, text=f"{ICONS[choice]} {choice}",
        font=("Helvetica", 12), width=10,
        command=lambda c=choice: play(c)
    ).pack(side=tk.LEFT, padx=6)

tk.Button(root, text="Reset", font=("Helvetica", 10), command=reset).pack(pady=10)

root.mainloop()