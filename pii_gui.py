import re
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext

# Regex patterns
patterns = {
    "Email": r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}",
    "Phone": r"\b[6-9]\d{9}\b",
    "Aadhaar": r"\b\d{4}\s\d{4}\s\d{4}\b",
    "PAN": r"\b[A-Z]{5}[0-9]{4}[A-Z]\b",
    "Credit Card": r"\b(?:\d{4}\s){3}\d{4}\b"
}

def detect_pii(text):
    results = {}
    for key, pattern in patterns.items():
        results[key] = re.findall(pattern, text)
    return results

def open_file():
    filepath = filedialog.askopenfilename(title="Select a text file", filetypes=[("Text Files", "*.txt")])
    if not filepath:
        return
    
    with open(filepath, "r") as f:
        content = f.read()

    results = detect_pii(content)
    display_results(results)

def display_results(results):
    output_box.delete(1.0, tk.END)
    output_box.insert(tk.END, "PII Detection Results\n")
    output_box.insert(tk.END, "=======================\n\n")

    for key, values in results.items():
        output_box.insert(tk.END, f"{key}:\n")
        if values:
            for v in values:
                output_box.insert(tk.END, f"  • {v}\n")
        else:
            output_box.insert(tk.END, "  No instances found.\n")
        output_box.insert(tk.END, "\n")

def save_report():
    report_text = output_box.get(1.0, tk.END)
    if len(report_text.strip()) < 10:
        messagebox.showwarning("Warning", "Nothing to save! Run a scan first.")
        return
    
    filepath = filedialog.asksaveasfilename(defaultextension=".txt",
                                            filetypes=[("Text Files", "*.txt")],
                                            title="Save Report As")
    if filepath:
        with open(filepath, "w") as f:
            f.write(report_text)
        messagebox.showinfo("Success", "Report saved successfully!")

# Build UI
root = tk.Tk()
root.title("PII Detection Tool")
root.geometry("700x500")
root.configure(bg="#f3f4f6")

title = tk.Label(root, text="PII Detection Tool", font=("Arial", 20, "bold"), bg="#f3f4f6")
title.pack(pady=10)

button_frame = tk.Frame(root, bg="#f3f4f6")
button_frame.pack(pady=5)

open_btn = tk.Button(button_frame, text="Select File", command=open_file, font=("Arial", 12), width=12, bg="#4ade80")
open_btn.grid(row=0, column=0, padx=10)

save_btn = tk.Button(button_frame, text="Save Report", command=save_report, font=("Arial", 12), width=12, bg="#60a5fa")
save_btn.grid(row=0, column=1, padx=10)

output_box = scrolledtext.ScrolledText(root, wrap=tk.WORD, font=("Consolas", 12), width=80, height=20)
output_box.pack(padx=15, pady=10)

root.mainloop()
