from tkinter import *
from tkinter import ttk
from googletrans import Translator

translator = Translator()

# Translate function
def translate_text():
    text = input_text.get("1.0", END).strip()
    src = source_lang.get()
    dest = target_lang.get()

    translated = translator.translate(text, src=src, dest=dest)

    output_text.delete("1.0", END)
    output_text.insert(END, translated.text)

# Copy output
def copy_text():
    root.clipboard_clear()
    root.clipboard_append(output_text.get("1.0", END))

# Clear all
def clear_all():
    input_text.delete("1.0", END)
    output_text.delete("1.0", END)

# Swap languages
def swap_lang():
    s = source_lang.get()
    d = target_lang.get()
    source_lang.set(d)
    target_lang.set(s)


root = Tk()
root.title("Translator Pro")
root.geometry("650x600")
root.config(bg="#1e1e2f")

# Title
Label(root, text="🌍 Translator Pro",
      font=("Arial", 20, "bold"),
      bg="#1e1e2f", fg="white").pack(pady=10)

# Input
Label(root, text="Enter Text", bg="#1e1e2f", fg="white").pack()

input_text = Text(root, height=6, width=55,
                  bg="#2d2d44", fg="white",
                  font=("Arial", 11))
input_text.pack(pady=5)

# Language list
languages = {
    "English": "en",
    "Hindi": "hi",
    "Telugu": "te",
    "Tamil": "ta",
    "Malayalam": "ml",
    "Kannada": "kn",
    "French": "fr",
    "Spanish": "es"
}

lang_names = list(languages.keys())

# Language frame
frame = Frame(root, bg="#1e1e2f")
frame.pack(pady=10)

Label(frame, text="From", bg="#1e1e2f", fg="white").grid(row=0, column=0)

source_lang = ttk.Combobox(frame, values=lang_names, width=15)
source_lang.set("English")
source_lang.grid(row=0, column=1, padx=5)

Label(frame, text="To", bg="#1e1e2f", fg="white").grid(row=0, column=2)

target_lang = ttk.Combobox(frame, values=lang_names, width=15)
target_lang.set("Telugu")
target_lang.grid(row=0, column=3, padx=5)

# Buttons
btn_frame = Frame(root, bg="#1e1e2f")
btn_frame.pack(pady=10)

Button(btn_frame, text="Translate 🔄", command=translate_text,
       bg="#0077b6", fg="white", width=12).grid(row=0, column=0, padx=5)

Button(btn_frame, text="Swap 🔁", command=swap_lang,
       bg="#00a896", fg="white", width=10).grid(row=0, column=1, padx=5)

Button(btn_frame, text="Copy 📋", command=copy_text,
       bg="#8338ec", fg="white", width=10).grid(row=0, column=2, padx=5)

Button(btn_frame, text="Clear 🧹", command=clear_all,
       bg="#ef476f", fg="white", width=10).grid(row=0, column=3, padx=5)

# Output
Label(root, text="Translated Text", bg="#1e1e2f", fg="white").pack()

output_text = Text(root, height=6, width=55,
                   bg="#2d2d44", fg="#00ffcc",
                   font=("Arial", 11))
output_text.pack(pady=5)

root.mainloop()