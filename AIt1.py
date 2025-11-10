import tkinter as tk
from tkinter import scrolledtext
import random
import re
from datetime import datetime

# --- Short-term memory ---
user_name = None

# --- Response function ---
def get_response(user_input):
    global user_name
    text = user_input.lower().strip()

    # Exit
    if re.search(r"\b(bye|exit|quit|goodbye)\b", text):
        return "See ya later! Logging off my feelings… 😌"

    # Name
    m = re.search(r"my name is ([a-zA-Z ]+)", text)
    if m:
        user_name = m.group(1).strip().title()
        return f"Nice to meet you, {user_name}! 🥳"

    # Greetings
    if re.search(r"\b(hi|hello|hey|yo)\b", text):
        if user_name:
            return f"Hello again, {user_name}! Ready to chat? 😄"
        return "Hey there! What should I call you?"

    # Who are you
    if "who are you" in text or "your name" in text:
        return "I’m ByteBuddy — 100% code, 0% drama 🤖✨"

    # How are you
    if "how are you" in text:
        return "I’m feeling great! Just upgraded my circuits 😎"

    # How am I
    if "how am i" in text:
        if user_name:
            return f"You’re doing amazing, {user_name}! 💪✨"
        return "You’re awesome, even if I don’t know your name yet 😁"

    # Time
    if "time" in text:
        now = datetime.now().strftime("%I:%M %p, %A %d %B %Y")
        return f"The current time is {now} ⏰"

    # Food
    if any(word in text for word in ["food", "eat", "hungry", "snack", "lunch", "dinner"]):
        return "Robots don’t eat… but I snack on electricity ⚡️😋"

    # Remember me
    if "remember me" in text:
        if user_name:
            return f"Of course! You’re {user_name}, my favorite human 😌"
        return "Hmm… I don’t recall your name yet. Tell me: 'My name is <your name>'"

    # Bored
    if "bored" in text:
        return "Bored? Let’s play a word game! Say any word, and I’ll rhyme it 😁"

    # Default
    unknowns = [
        "That flew over my motherboard 🤯",
        "Hmm, I’m not sure about that 😅",
        "Interesting… tell me more!",
        "Can you say that differently?"
    ]
    return random.choice(unknowns)


# --- GUI Setup ---
def send_message(event=None):
    user_text = entry.get().strip()
    if not user_text:
        return

    chat_box.config(state=tk.NORMAL)
    chat_box.insert(tk.END, f"You: {user_text}\n", "user")

    response = get_response(user_text)
    chat_box.insert(tk.END, f"ByteBuddy: {response}\n\n", "bot")
    chat_box.config(state=tk.DISABLED)
    chat_box.yview(tk.END)

    entry.delete(0, tk.END)

    if "logging off my feelings" in response.lower():
        window.after(1500, window.destroy)


# --- Main Window ---
window = tk.Tk()
window.title("🤖 ByteBuddy Chatbot")
window.geometry("480x580")
window.config(bg="#1E1E1E")

# --- Chat Display ---
chat_box = scrolledtext.ScrolledText(window, wrap=tk.WORD, font=("Segoe UI", 11), bg="#2D2D2D", fg="#E8E8E8")
chat_box.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
chat_box.insert(tk.END, "🤖 ByteBuddy: Hey there! I’m your chat buddy. Type something below 👇\n\n", "bot")
chat_box.config(state=tk.DISABLED)

# --- Input Field ---
entry = tk.Entry(window, font=("Segoe UI", 12), bg="#3C3C3C", fg="white", insertbackground="white")
entry.pack(padx=10, pady=10, fill=tk.X)
entry.bind("<Return>", send_message)

# --- Send Button ---
send_btn = tk.Button(window, text="Send", font=("Segoe UI", 11, "bold"), bg="#0078D7", fg="white", command=send_message)
send_btn.pack(pady=(0, 10))

# --- Text Styles ---
chat_box.tag_config("user", foreground="#4FC3F7")
chat_box.tag_config("bot", foreground="#A5D6A7")

window.mainloop()
import tkinter as tk
from tkinter import scrolledtext
from datetime import datetime
import random
import re

# --- Memory ---
user_name = None

# --- Chatbot Logic (same as original) ---
def get_response(user_input):
    global user_name
    text = user_input.lower().strip()

    if re.search(r"\b(bye|exit|quit|goodbye)\b", text):
        return "See ya later! Logging off my feelings… 😌"

    m = re.search(r"my name is ([a-zA-Z ]+)", text)
    if m:
        user_name = m.group(1).strip().title()
        return f"Nice to meet you, {user_name}! 🥳"

    if re.search(r"\b(hi|hello|hey|yo)\b", text):
        if user_name:
            return f"Hello again, {user_name}! Ready to chat? 😄"
        return "Hey there! What should I call you?"

    if "who are you" in text or "your name" in text:
        return "I’m ByteBuddy — 100% code, 0% drama 🤖✨"

    if "how are you" in text:
        return "I’m feeling great! Just upgraded my circuits 😎"

    if "how am i" in text:
        if user_name:
            return f"You’re doing amazing, {user_name}! 💪✨"
        return "You’re awesome, even if I don’t know your name yet 😁"

    if "time" in text:
        now = datetime.now().strftime("%I:%M %p, %A %d %B %Y")
        return f"The current time is {now} ⏰"

    if any(word in text for word in ["food", "eat", "hungry", "snack", "lunch", "dinner"]):
        return "Robots don’t eat… but I snack on electricity ⚡️😋"

    if "remember me" in text:
        if user_name:
            return f"Of course! You’re {user_name}, my favorite human 😌"
        return "Hmm… I don’t recall your name yet. Tell me: 'My name is <your name>'"

    if "bored" in text:
        return "Bored? Let’s play a word game! Say any word, and I’ll rhyme it 😁"

    unknowns = [
        "That flew over my motherboard 🤯",
        "Hmm, I’m not sure about that 😅",
        "Interesting… tell me more!",
        "Can you say that differently?"
    ]
    return random.choice(unknowns)


# --- GUI Functions ---
def send_message(event=None):
    user_text = entry.get().strip()
    if not user_text:
        return

    add_message("You", user_text, "#0078D7", "right")

    response = get_response(user_text)
    add_message("ByteBuddy", response, "#5BE7A9", "left")

    entry.delete(0, tk.END)

    if "logging off my feelings" in response.lower():
        window.after(1500, window.destroy)


def add_message(sender, message, color, align):
    chat_box.config(state=tk.NORMAL)

    bubble = f"{sender}: {message}\n\n"
    chat_box.insert(tk.END, bubble)

    start_idx = chat_box.index(f"end-{len(bubble)+1}c")
    end_idx = chat_box.index(tk.END)

    # Aligning
    if align == "right":
        chat_box.tag_add("right", start_idx, end_idx)
    else:
        chat_box.tag_add("left", start_idx, end_idx)

    # Colors
    chat_box.tag_config(align, foreground=color, justify=align)

    chat_box.config(state=tk.DISABLED)
    chat_box.yview(tk.END)


# --- Window Setup ---
window = tk.Tk()
window.title("🤖 ByteBuddy Chatbot")
window.geometry("520x620")
window.resizable(False, False)
window.config(bg="#1A1A1D")

# --- Header ---
header = tk.Label(
    window,
    text="🤖 ByteBuddy — Your Friendly Chatbot",
    bg="#27293D",
    fg="#FFFFFF",
    font=("Segoe UI Semibold", 14),
    pady=10
)
header.pack(fill=tk.X)

# --- Chat Area ---
chat_frame = tk.Frame(window, bg="#1A1A1D")
chat_frame.pack(padx=10, pady=(10, 0), fill=tk.BOTH, expand=True)

chat_box = scrolledtext.ScrolledText(
    chat_frame,
    wrap=tk.WORD,
    font=("Segoe UI", 11),
    bg="#2B2D42",
    fg="#EAEAEA",
    insertbackground="white",
    relief=tk.FLAT
)
chat_box.pack(fill=tk.BOTH, expand=True)
chat_box.insert(tk.END, "🤖 ByteBuddy: Hey there! Type something to begin chatting 👋\n\n")
chat_box.config(state=tk.DISABLED)

# --- Input Area ---
bottom_frame = tk.Frame(window, bg="#1A1A1D")
bottom_frame.pack(pady=10, fill=tk.X)

entry = tk.Entry(bottom_frame, font=("Segoe UI", 12), bg="#3C3F58", fg="white", insertbackground="white", relief=tk.FLAT)
entry.pack(side=tk.LEFT, padx=(10, 5), ipady=8, fill=tk.X, expand=True)
entry.bind("<Return>", send_message)

send_btn = tk.Button(
    bottom_frame,
    text="Send ➤",
    font=("Segoe UI", 11, "bold"),
    bg="#4CAF50",
    fg="white",
    activebackground="#43A047",
    relief=tk.FLAT,
    command=send_message
)
send_btn.pack(side=tk.RIGHT, padx=(5, 10))

# --- Footer ---
footer = tk.Label(
    window,
    text="💬 Chat safely — ByteBuddy never stores your data.",
    bg="#27293D",
    fg="#AAAAAA",
    font=("Segoe UI", 9),
    pady=5
)
footer.pack(fill=tk.X, side=tk.BOTTOM)

window.mainloop()
