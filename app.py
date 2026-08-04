import tkinter as tk
from tkinter import filedialog, messagebox
import os
from converter import convert_images_to_pdf

selected_images = []

def select_images():
    global selected_images
    files = filedialog.askopenfilenames(
        title="Select Images",
        filetypes=[
            ("Image Files", "*.jpg *.jpeg *.png *.bmp")
        ]
    )

    if files:
        selected_images = list(files)
        listbox.delete(0, tk.END)

        for file in selected_images:
            listbox.insert(tk.END, os.path.basename(file))

def convert_pdf():
    if not selected_images:
        messagebox.showwarning("Warning", "Please select images first.")
        return

    save_path = filedialog.asksaveasfilename(
        defaultextension=".pdf",
        filetypes=[("PDF Files", "*.pdf")],
        title="Save PDF As"
    )

    if save_path:
        success, message = convert_images_to_pdf(selected_images, save_path)

        if success:
            messagebox.showinfo("Success", message)
        else:
            messagebox.showerror("Error", message)

root = tk.Tk()
root.title("Image to PDF Converter")
root.geometry("600x450")
root.resizable(False, False)

title = tk.Label(
    root,
    text="Image to PDF Converter",
    font=("Arial", 18, "bold")
)
title.pack(pady=15)

btn_select = tk.Button(
    root,
    text="Select Images",
    font=("Arial", 12),
    command=select_images
)
btn_select.pack(pady=10)

listbox = tk.Listbox(root, width=60, height=12)
listbox.pack(pady=10)

btn_convert = tk.Button(
    root,
    text="Convert to PDF",
    font=("Arial", 12),
    command=convert_pdf
)
btn_convert.pack(pady=15)

root.mainloop()