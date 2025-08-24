import tkinter as tk
from tkinter import ttk, messagebox

from widgets.contact_field import ContactField
from utils.validator import is_valid_contact


class SmartContactApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Smart Contact Entry")
        self.geometry("400x300")

        # Style for hover effect
        style = ttk.Style()
        style.configure("Highlight.TEntry", fieldbackground="#e0ffe0")

        # Contact Form
        self.fields = {}
        for label in ["Name", "Phone", "Email"]:
            field = ContactField(self, label)
            field.pack(fill="x", padx=10, pady=5)
            self.fields[label] = field

        # Save Button
        self.save_btn = ttk.Button(self, text="Save Contact", command=self.save_contact, state="disabled")
        self.save_btn.pack(pady=15)

        # Key Bindings
        self.bind_all("<KeyRelease>", self.validate_form)
        self.bind_all("<Control-s>", lambda e: self.save_contact())
        self.bind_all("<Return>", lambda e: self.save_contact())
        
    def validate_form(self, event=None):
        contact_data = {label: field.get_value() for label, field in self.fields.items()}
        if is_valid_contact(contact_data):
            self.save_btn.config(state="normal")
        else:
            self.save_btn.config(state="disabled")

    def save_contact(self):
        contact_data = {label: field.get_value() for label, field in self.fields.items()}
        if not is_valid_contact(contact_data):
            messagebox.showerror("Error", "All fields are required!")
            return
        messagebox.showinfo("Success", f"Contact Saved:\n{contact_data}")


if __name__ == "__main__":
    app = SmartContactApp()
    app.mainloop()
