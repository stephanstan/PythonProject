import tkinter as tk


def on_button_click():
    name = entry.get()
    label.config(text=f"Hello {name}")


root = tk.Tk()
root.title("Basic Tkinter GUI")

entry = tk.Entry(root)
entry.pack(pady=10)

button = tk.Button(root, text="Submit", command=on_button_click)
button.pack(pady=5)

label = tk.Label(root, text="")
label.pack(pady=10)

root.mainloop()
