
import tkinter as tk
import datetime
import random

# ==========================================
# CHATBOT RESPONSES
# ==========================================
jokes = [
    "Why don’t programmers like nature? Too many bugs!",
    "Why was the computer cold? Because it left its Windows open!",
    "Why do Python programmers wear glasses? Because they can’t C!"
]

def chatbot_response(user_input):
    user_input = user_input.lower()

    if user_input == "bye":
        return "Goodbye! Have a nice day."

    elif "hello" in user_input or "hi" in user_input:
        return "Hello! How can I help you?"

    elif "your name" in user_input:
        return "I am a Rule-Based Chatbot."

    elif "how are you" in user_input:
        return "I am fine. Thanks for asking!"

    elif "time" in user_input:
        return "Current time is " + datetime.datetime.now().strftime("%H:%M:%S")

    elif "date" in user_input:
        return "Today's date is " + datetime.datetime.now().strftime("%d-%m-%Y")

    elif "joke" in user_input:
        return random.choice(jokes)

    elif "help" in user_input:
        return "Ask me about:\n• Time\n• Date\n• Jokes\n• Greetings"

    elif "thank" in user_input:
        return "You're welcome!"

    else:
        return "Sorry, I don't understand that."

# ==========================================
# ADD CHAT BUBBLE
# ==========================================
def add_message(message, sender):

    msg_frame = tk.Frame(chat_frame, bg="#0B1F3A")

    if sender == "user":
        bubble = tk.Label(
            msg_frame,
            text=message,
            bg="#0084FF",
            fg="white",
            font=("Segoe UI", 11),
            padx=12,
            pady=8,
            wraplength=350,
            justify="left"
        )

        bubble.pack(anchor="e", padx=10)

    else:
        bubble = tk.Label(
            msg_frame,
            text=message,
            bg="#1E3A5F",
            fg="white",
            font=("Segoe UI", 11),
            padx=12,
            pady=8,
            wraplength=350,
            justify="left"
        )

        bubble.pack(anchor="w", padx=10)

    msg_frame.pack(fill="x", pady=4)

    canvas.update_idletasks()
    canvas.yview_moveto(1)

# ==========================================
# SEND MESSAGE
# ==========================================
def send_message():

    user_message = entry_box.get().strip()

    if user_message == "":
        return

    add_message(user_message, "user")

    bot_reply = chatbot_response(user_message)

    add_message(bot_reply, "bot")

    entry_box.delete(0, tk.END)

    if user_message.lower() == "bye":
        root.after(1000, root.destroy)

# ==========================================
# WINDOW
# ==========================================
root = tk.Tk()
root.title("Dark Blue Chat Messenger")
root.geometry("650x750")
root.configure(bg="#0B1F3A")

# ==========================================
# HEADER
# ==========================================
header = tk.Frame(root, bg="#102A4C", height=60)
header.pack(fill="x")

title = tk.Label(
    header,
    text="💬 Chat Messenger",
    bg="#102A4C",
    fg="white",
    font=("Segoe UI", 16, "bold")
)

title.pack(pady=15)

# ==========================================
# CHAT AREA
# ==========================================
canvas = tk.Canvas(
    root,
    bg="#0B1F3A",
    highlightthickness=0
)

scrollbar = tk.Scrollbar(
    root,
    orient="vertical",
    command=canvas.yview
)

canvas.configure(yscrollcommand=scrollbar.set)

scrollbar.pack(side="right", fill="y")
canvas.pack(side="left", fill="both", expand=True)

chat_frame = tk.Frame(
    canvas,
    bg="#0B1F3A"
)

canvas.create_window(
    (0, 0),
    window=chat_frame,
    anchor="nw"
)

def on_frame_configure(event):
    canvas.configure(scrollregion=canvas.bbox("all"))

chat_frame.bind("<Configure>", on_frame_configure)

# ==========================================
# INPUT AREA
# ==========================================
bottom_frame = tk.Frame(
    root,
    bg="#102A4C"
)

bottom_frame.pack(fill="x")

entry_box = tk.Entry(
    bottom_frame,
    font=("Segoe UI", 12),
    bg="#1E3A5F",
    fg="white",
    insertbackground="white",
    relief="flat"
)

entry_box.pack(
    side="left",
    fill="x",
    expand=True,
    padx=10,
    pady=10
)

send_btn = tk.Button(
    bottom_frame,
    text="➤",
    bg="#0084FF",
    fg="white",
    font=("Segoe UI", 14, "bold"),
    relief="flat",
    command=send_message
)

send_btn.pack(
    side="right",
    padx=10,
    pady=10
)

entry_box.bind("<Return>", lambda e: send_message())

# ==========================================
# WELCOME MESSAGE
# ==========================================
add_message(
    "Hello 👋\nI am your chatbot.\n\nType 'help' to see available commands.",
    "bot"
)

root.mainloop()
