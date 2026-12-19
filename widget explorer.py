import tkinter as tk
from tkinter import ttk, messagebox


root = tk.Tk()
root.title("Shehryar created this GUI for Tkinter Widget Explorer")
root.geometry("940x760")
root.minsize(760, 620)
root.columnconfigure(0, weight=1)
root.rowconfigure(0, weight=1)

menubar = tk.Menu(root)

file_menu = tk.Menu(menubar, tearoff=0)
file_menu.add_command(label="Exit", command=root.destroy)
menubar.add_cascade(label="File", menu=file_menu)

help_menu = tk.Menu(menubar, tearoff=0)
help_menu.add_command(
    label="About",
    command=lambda: messagebox.showinfo(
        "About",
        "Shehryar created this GUI for Tkinter Widget Explorer\n\nDemonstrates common tkinter/ttk widgets."
    )
)
menubar.add_cascade(label="Help", menu=help_menu)

root.config(menu=menubar)

main = ttk.Frame(root, padding=12)
main.grid(row=0, column=0, sticky="nsew")
main.columnconfigure(1, weight=1)


subscribe_var = tk.BooleanVar(value=True)
experience_var = tk.StringVar(value="Beginner")
language_var = tk.StringVar(value="Python")
volume_var = tk.IntVar(value=50)
quantity_var = tk.IntVar(value=1)
progress_var = tk.DoubleVar(value=0)
status_var = tk.StringVar(value="Ready.")


def greet():
    name = name_entry.get().strip() or "stranger"
    level = experience_var.get()
    language = language_var.get()

    selected = fruit_list.curselection()
    fruit = fruit_list.get(selected[0]) if selected else "no fruit"

    subscribed = "yes" if subscribe_var.get() else "no"

    status_var.set(
        f"Hello {name}! Experience={level}, language={language}, "
        f"fruit={fruit}, subscribed={subscribed}"
    )


def run_progress():
    progress_var.set(0)

    def step():
        if progress_var.get() < 100:
            progress_var.set(min(100, progress_var.get() + 10))
            root.after(120, step)
        else:
            status_var.set("Progress finished.")

    step()



title_label = ttk.Label(
    main,
    text="Shehryar created this GUI for Tkinter Widget Explorer",
    font=("Segoe UI", 18, "bold")
)
title_label.grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 12))


name_label = ttk.Label(main, text="Name:")
name_label.grid(row=1, column=0, sticky="w", padx=(0, 8), pady=4)

name_entry = ttk.Entry(main, width=40)
name_entry.grid(row=1, column=1, sticky="ew", pady=4)
name_entry.insert(0, "Ada")


greet_button = ttk.Button(main, text="Greet", command=greet)
greet_button.grid(row=2, column=0, columnspan=2, sticky="w", pady=6)


subscribe_check = ttk.Checkbutton(
    main,
    text="Subscribe to updates",
    variable=subscribe_var
)
subscribe_check.grid(row=3, column=0, columnspan=2, sticky="w", pady=4)


radio_frame = ttk.Frame(main)
radio_frame.grid(row=4, column=0, columnspan=2, sticky="w", pady=4)

experience_label = ttk.Label(radio_frame, text="Experience:")
experience_label.grid(row=0, column=0, padx=(0, 8))

for index, level in enumerate(("Beginner", "Intermediate", "Advanced"), start=1):
    radio = ttk.Radiobutton(
        radio_frame,
        text=level,
        value=level,
        variable=experience_var
    )
    radio.grid(row=0, column=index, padx=4)


language_label = ttk.Label(main, text="Favorite language:")
language_label.grid(row=5, column=0, sticky="w", padx=(0, 8), pady=4)

language_combo = ttk.Combobox(
    main,
    textvariable=language_var,
    values=("Python", "JavaScript", "Java", "C++", "Rust"),
    state="readonly"
)
language_combo.grid(row=5, column=1, sticky="ew", pady=4)


list_frame = ttk.Frame(main)
list_frame.grid(row=6, column=0, columnspan=2, sticky="nsew", pady=4)
list_frame.columnconfigure(0, weight=1)

fruit_label = ttk.Label(list_frame, text="Pick a fruit:")
fruit_label.grid(row=0, column=0, sticky="w")

fruit_list = tk.Listbox(list_frame, height=4, exportselection=False)
fruit_list.grid(row=1, column=0, sticky="ew")

fruit_scroll = ttk.Scrollbar(
    list_frame,
    orient="vertical",
    command=fruit_list.yview
)
fruit_scroll.grid(row=1, column=1, sticky="ns")

fruit_list.configure(yscrollcommand=fruit_scroll.set)

for fruit in ("Apple", "Banana", "Cherry", "Date", "Elderberry", "Fig"):
    fruit_list.insert(tk.END, fruit)

fruit_list.selection_set(0)


notes_label = ttk.Label(main, text="Notes:")
notes_label.grid(row=7, column=0, sticky="nw", padx=(0, 8), pady=4)

notes_text = tk.Text(main, height=5, width=50, wrap="word")
notes_text.grid(row=7, column=1, sticky="nsew", pady=4)
notes_text.insert("1.0", "Type some notes here...")

main.rowconfigure(7, weight=1)


volume_label_text = ttk.Label(main, text="Volume:")
volume_label_text.grid(row=8, column=0, sticky="w", padx=(0, 8), pady=4)

volume_scale = ttk.Scale(
    main,
    from_=0,
    to=100,
    variable=volume_var,
    orient="horizontal"
)
volume_scale.grid(row=8, column=1, sticky="ew", pady=4)

volume_value_label = ttk.Label(main, textvariable=volume_var)
volume_value_label.grid(row=8, column=2, sticky="w", padx=(8, 0))

quantity_label = ttk.Label(main, text="Quantity:")
quantity_label.grid(row=9, column=0, sticky="w", padx=(0, 8), pady=4)

quantity_spin = tk.Spinbox(
    main,
    from_=1,
    to=10,
    textvariable=quantity_var,
    width=8
)
quantity_spin.grid(row=9, column=1, sticky="w", pady=4)


progress_bar = ttk.Progressbar(
    main,
    maximum=100,
    variable=progress_var,
    mode="determinate"
)
progress_bar.grid(row=10, column=0, columnspan=2, sticky="ew", pady=(10, 4))

progress_button = ttk.Button(
    main,
    text="Run progress",
    command=run_progress
)
progress_button.grid(row=11, column=0, sticky="w", pady=4)


separator = ttk.Separator(main, orient="horizontal")
separator.grid(row=12, column=0, columnspan=2, sticky="ew", pady=10)


status_label = ttk.Label(
    main,
    textvariable=status_var,
    relief="sunken",
    anchor="w"
)
status_label.grid(row=13, column=0, columnspan=2, sticky="ew")

root.mainloop()