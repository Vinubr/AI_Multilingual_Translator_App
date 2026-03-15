import tkinter as tk
from tkinter import ttk
from deep_translator import GoogleTranslator
def translate_text():
    input_text = input_box.get("1.0", tk.END).strip()
    selected_language = language_dropdown.get()

    if input_text == "":
        output_box.delete("1.0", tk.END)
        output_box.insert(tk.END, "⚠ Please enter text to translate")
        return

    language_code = languages[selected_language]

    try:
        translated = GoogleTranslator(source="auto", target=language_code).translate(input_text)

        output_box.delete("1.0", tk.END)
        output_box.insert(tk.END, translated)

    except Exception:
        output_box.delete("1.0", tk.END)
        output_box.insert(tk.END, "❌ Translation failed. Check internet connection.")

def on_enter(e):
    translate_btn['background'] = "#45a049"


def on_leave(e):
    translate_btn['background'] = "#4CAF50"

root = tk.Tk()
root.title("AI Multilingual Translator")
root.geometry("650x500")
root.configure(bg="#1e1e2f")
title = tk.Label(
    root,
    text="🌍 AI Multilingual Translator",
    font=("Segoe UI", 20, "bold"),
    fg="white",
    bg="#1e1e2f"
)

title.pack(pady=15)

subtitle = tk.Label(
    root,
    text="Translate text instantly into multiple languages",
    font=("Segoe UI", 10),
    fg="#bbbbbb",
    bg="#1e1e2f"
)

subtitle.pack()
input_label = tk.Label(
    root,
    text="Enter Text",
    font=("Segoe UI", 12),
    fg="white",
    bg="#1e1e2f"
)

input_label.pack(pady=(20, 5))

input_box = tk.Text(
    root,
    height=5,
    width=70,
    font=("Segoe UI", 11),
    bd=0,
    bg="#2b2b3c",
    fg="white",
    insertbackground="white"
)

input_box.pack(pady=5)
languages = {
    "Hindi": "hi",
    "Spanish": "es",
    "French": "fr",
    "German": "de",
    "Japanese": "ja",
    "Chinese": "zh-cn"
}

dropdown_label = tk.Label(
    root,
    text="Select Language",
    font=("Segoe UI", 12),
    fg="white",
    bg="#1e1e2f"
)

dropdown_label.pack(pady=(20, 5))

language_dropdown = ttk.Combobox(
    root,
    values=list(languages.keys()),
    font=("Segoe UI", 11),
    width=30
)

language_dropdown.pack()
language_dropdown.current(0)
translate_btn = tk.Button(
    root,
    text="Translate",
    font=("Segoe UI", 12, "bold"),
    bg="#4CAF50",
    fg="white",
    width=15,
    bd=0,
    cursor="hand2",
    command=translate_text
)

translate_btn.pack(pady=20)

translate_btn.bind("<Enter>", on_enter)
translate_btn.bind("<Leave>", on_leave)
output_label = tk.Label(
    root,
    text="Translated Text",
    font=("Segoe UI", 12),
    fg="white",
    bg="#1e1e2f"
)

output_label.pack(pady=(10, 5))

output_box = tk.Text(
    root,
    height=5,
    width=70,
    font=("Segoe UI", 11),
    bd=0,
    bg="#2b2b3c",
    fg="#00ffcc"
)

output_box.pack(pady=5)
root.mainloop()