import tkinter as tk
from tkinter import ttk
source_combo["values"] = ("Auto Detect", "English", "Hindi", "Telugu", "Tamil", "French")
source_combo.current(0)
source_combo.pack(pady=5)

target_label = tk.Label(root, text="Target Language:")
target_label.pack()

target_combo = ttk.Combobox(root)
target_combo["values"] = ("English", "Hindi", "Telugu", "Tamil", "French")
target_combo.current(2)
target_combo.pack(pady=5)
from deep_translator import GoogleTranslator
def clear_text():
        text_box.delete("1.0", tk.END)
        result_box.delete("1.0", tk.END)
def translate_text():
    text = text_box.get("1.0", tk.END).strip()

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

    translated = GoogleTranslator(source=source, target=target).translate(text)

    result_box.delete("1.0", tk.END)
    result_box.insert(tk.END, translated)
 
result_label = tk.Label(root, text="Translated Text:")
result_label.pack()

result_box = tk.Text(root, height=5, width=40)
result_box.pack(pady=10)
translate_button = tk.Button(root, text="Translate", command=translate_text)
translate_button.pack(pady=10)
clear_button = tk.Button(root, text="Clear", command=clear_text)
clear_button.pack(pady=5)

exit_button = tk.Button(root, text="Exit", command=root.destroy)
exit_button.pack(pady=5)
root.mainloop()import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("Language Translation Tool")
root.geometry("650x550")

title = tk.Label(
    root,
    text="🌍 Language Translation Tool",
    font=("Arial", 18, "bold")
)
title.pack(pady=10)

label = tk.Label(root, text="Enter Text:")
label.pack()

text_box = tk.Text(root, height=5, width=40)
text_box.pack(pady=10)
source_label = tk.Label(root, text="Source Language:")
source_label.pack()

source_combo = ttk.Combobox(root)