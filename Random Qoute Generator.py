import tkinter as tk
import random

# Quotes data
quotes = [
    ("The best way to predict the future is to create it.", "Peter Drucker"),
    ("Success is not final, failure is not fatal.", "Winston Churchill"),
    ("Dream big and dare to fail.", "Norman Vaughan"),
    ("Believe you can and you're halfway there.", "Theodore Roosevelt"),
    ("Your time is limited, so don’t waste it living someone else’s life.", "Steve Jobs"),
    ("Learning never exhausts the mind.", "Leonardo da Vinci")
]

# Function to show random quote
def show_quote():
    quote, author = random.choice(quotes)
    quote_label.config(text=f"“{quote}”")
    author_label.config(text=f"- {author}")

# Main window
app = tk.Tk()
app.title("Random Quote Generator")
app.geometry("600x300")
app.config(bg="#f5f5f5")

# Title
title_label = tk.Label(
    app,
    text="✨ Random Quote Generator ✨",
    font=("Arial", 18, "bold"),
    bg="#f5f5f5"
)
title_label.pack(pady=20)

# Quote text
quote_label = tk.Label(
    app,
    text="",
    font=("Arial", 14),
    wraplength=500,
    justify="center",
    bg="#f5f5f5"
)
quote_label.pack(pady=15)

# Author
author_label = tk.Label(
    app,
    text="",
    font=("Arial", 12, "italic"),
    bg="#f5f5f5"
)
author_label.pack(pady=5)

# Button
new_quote_btn = tk.Button(
    app,
    text="New Quote",
    font=("Arial", 12, "bold"),
    command=show_quote,
    bg="#4CAF50",
    fg="white",
    padx=20,
    pady=10
)
new_quote_btn.pack(pady=20)

# Show a quote at startup
show_quote()

# Run app
app.mainloop()
