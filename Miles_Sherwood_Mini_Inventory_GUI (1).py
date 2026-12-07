# Mini Inventory GUI - Week 9 Practice
import tkinter as tk
from tkinter import messagebox

# Add equipment to the list
def add_equipment():
    name = equipment_entry.get().strip()

    if name == "":
        messagebox.showinfo("Missing Equipment", "Please enter an equipment name.")
    else:
        equipment_list.insert(tk.END, name)
        equipment_entry.delete(0, tk.END)
        count_label.config(text="Number of entries: " + str(equipment_list.size()))


# Create the window
window = tk.Tk()
window.title("Mini Inventory GUI")
window.geometry("420x350")

# Frame for input and Add button
form_frame = tk.Frame(window)
form_frame.pack(pady=15)

tk.Label(form_frame, text="Equipment Name:").grid(row=0, column=0, padx=5, pady=5)

equipment_entry = tk.Entry(form_frame, width=20)
equipment_entry.grid(row=0, column=1, padx=5, pady=5)

tk.Button(form_frame, text="Add", command=add_equipment).grid(row=0, column=2, padx=5, pady=5)

# Frame for the Listbox and vertical Scrollbar
list_frame = tk.Frame(window)
list_frame.pack(pady=5)

equipment_list = tk.Listbox(list_frame, width=35, height=9)
equipment_list.pack(side="left")

scrollbar = tk.Scrollbar(list_frame, orient="vertical", command=equipment_list.yview)
scrollbar.pack(side="right", fill="y")
equipment_list.config(yscrollcommand=scrollbar.set)

# Entry count and Quit button
count_label = tk.Label(window, text="Number of entries: 0")
count_label.pack(pady=8)

tk.Button(window, text="Quit", command=window.destroy).pack(pady=5)

window.mainloop()
