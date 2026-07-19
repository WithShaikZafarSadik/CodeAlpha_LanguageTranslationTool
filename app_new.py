import tkinter as tk
from tkinter import ttk, messagebox
from deep_translator import GoogleTranslator

root = tk.Tk()
root.configure(bg="#EAF4FC")
root.title("Language Translation Tool")
root.geometry("900x1100")
root.resizable(True, True)

title = tk.Label(
    root,
    text="🌍 Language Translation Tool",
    font=("Arial", 16, "bold"),
    bg="#EAF4FC",
    fg="#003366"
)
title.pack(pady=5)
label = tk.Label(root, text="Enter Text:",font=("Arial", 12, "bold"))
label.pack()

text_box = tk.Text(root, height=6, width=60)
text_box.pack(pady=5)
char_label = tk.Label(root, text="Characters: 0",font=("Arial", 12, "bold"))
char_label.pack()
source_label = tk.Label(root, text="Source Language:", font=("Arial", 12, "bold"))
source_label.pack()

source_combo = ttk.Combobox(root)
source_combo["values"] = (
    "Auto Detect",
    "English",
    "Hindi",
    "Telugu",
    "Tamil",
    "French"
)
source_combo.current(0)
source_combo.pack(pady=5)
target_label = tk.Label(root, text="Target Language:", font=("Arial", 12, "bold"))
target_label.pack()

target_combo = ttk.Combobox(root)
target_combo["values"] = (
    "English",
    "Hindi",
    "Telugu",
    "Tamil",
    "French"
)
target_combo.current(0)
target_combo.pack(pady=5)
result_label = tk.Label(root, text="Translated Text:", font=("Arial", 12, "bold"))
result_label.pack()

result_box = tk.Text(root, height=6, width=60)
result_box.pack(pady=5)
def translate_text():
    text = text_box.get("1.0", tk.END).strip()
    if text == "":
        messagebox.showerror(
            "Error",
            "Please enter some text to translate."
    )
        return

    source_dict = {
        "Auto Detect": "auto",
        "English": "en",
        "Hindi": "hi",
        "Telugu": "te",
        "Tamil": "ta",
        "French": "fr"
    }

    target_dict = {
        "English": "en",
        "Hindi": "hi",
        "Telugu": "te",
        "Tamil": "ta",
        "French": "fr"
    }

    source = source_dict[source_combo.get()]
    target = target_dict[target_combo.get()]
    try:

        translated = GoogleTranslator(
        source=source,
        target=target
        ).translate(text)
        print(translated)
    
        result_box.delete("1.0", tk.END)
        result_box.insert(tk.END, translated)
    except Exception as e:
        messagebox.showerror("Translation Error", str(e))

translate_button = tk.Button(
    root,
    text="Translate",
    width=20,
    command=translate_text
)
translate_button.pack(pady=5)

def clear_text():
    text_box.delete("1.0", tk.END)
    result_box.delete("1.0", tk.END)
def copy_text():
    translated = result_box.get("1.0", tk.END).strip()

    if translated:
        root.clipboard_clear()
        root.clipboard_append(translated)
        messagebox.showinfo(
            "Copied",
            "Translated text copied to clipboard"
        )


clear_button = tk.Button(
    root,
    text="Clear",
    width=20,
    command=clear_text
)
clear_button.pack(pady=5)

copy_button = tk.Button(
    root,
    text="Copy",
    width=20,
    command=copy_text
)
copy_button.pack(pady=5)


exit_button = tk.Button(
    root,
    text="Exit",
    width=20,
    command=root.destroy
)
exit_button.pack(pady=5)

def update_count(event=None):
    count = len(text_box.get("1.0", tk.END)) - 1
    char_label.config(text=f"Characters: {count}")
    
text_box.bind("<KeyRelease>",update_count)
def swap_languages():
    source = source_combo.get()
    target = target_combo.get()

    if source != "Auto Detect":
        source_combo.set(target)
        target_combo.set(source)

swap_button = tk.Button(
    root,
    text="Swap Languages",
    width=20,
    command=swap_languages
)
swap_button.pack(pady=5)

root.mainloop()