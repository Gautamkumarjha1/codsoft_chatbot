import re
from datetime import datetime
import tkinter as tk

# ------------------ CORE LOGIC ------------------ #
def normalize(text):
    return text.lower().strip()

def get_response(user_input):
    text = normalize(user_input)

    if re.search(r"\b(hi|hello|hey)\b", text):
        return "Hello! How can I help you?"

    elif "your name" in text:
        return "I am a rule-based chatbot 🤖"

    elif "help" in text:
        return "Try asking about time, date, or greetings."

    elif "time" in text:
        return "Current time: " + datetime.now().strftime("%H:%M:%S")

    elif "date" in text:
        return "Today's date: " + datetime.now().strftime("%Y-%m-%d")

    elif text in ["bye", "exit", "quit"]:
        return "Goodbye! 👋"

    else:
        return "Sorry, I didn't understand that."

# ------------------ CLI MODE ------------------ #
def run_cli():
    print("Chatbot (CLI): Type 'exit' to quit.\n")
    while True:
        user_input = input("You: ")
        response = get_response(user_input)
        print("Bot:", response)

        if normalize(user_input) in ["bye", "exit", "quit"]:
            break

# ------------------ GUI MODE ------------------ #
def run_gui():
    def send_message():
        user_input = entry.get()
        if not user_input:
            return

        chat_log.insert(tk.END, "You: " + user_input + "\n")
        response = get_response(user_input)
        chat_log.insert(tk.END, "Bot: " + response + "\n\n")

        entry.delete(0, tk.END)

    root = tk.Tk()
    root.title("Rule-Based Chatbot")

    chat_log = tk.Text(root, height=20, width=50)
    chat_log.pack()

    entry = tk.Entry(root, width=40)
    entry.pack()

    send_button = tk.Button(root, text="Send", command=send_message)
    send_button.pack()

    root.mainloop()

# ------------------ MAIN -------2----------- #
if __name__ == "__main__":
    print("Select mode:")
    print("1. CLI Chatbot")
    print("2. GUI Chatbot")

    choice = input("Enter 1 or 2: ")

    if choice == "1":
        run_cli()
    elif choice == "2":
        run_gui()
    else:
        print("Invalid choice")
