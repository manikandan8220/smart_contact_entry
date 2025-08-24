import tkinter as tk
from tkinter import ttk


class ContactField(ttk.Frame):
    def __init__(self, master, label_text, **kwargs):
        super().__init__(master, **kwargs)

        self.var = tk.StringVar()

        # Label
        self.label = ttk.Label(self, text=label_text, width=12, anchor="w")
        self.label.pack(side="left", padx=5)

        # Entry
        self.entry = ttk.Entry(self, textvariable=self.var)
        self.entry.pack(side="left", fill="x", expand=True, padx=5)

        # Clear Button
        self.clear_btn = ttk.Button(self, text="✖", width=3, command=self.clear)
        self.clear_btn.pack(side="left", padx=2)

        # Hover highlight
        self.entry.bind("<Enter>", lambda e: self.entry.configure(style="Highlight.TEntry"))
        self.entry.bind("<Leave>", lambda e: self.entry.configure(style="TEntry"))

    def clear(self):
        self.var.set("")

    def get_value(self):
        return self.var.get()

    def set_value(self, value):
        self.var.set(value)
