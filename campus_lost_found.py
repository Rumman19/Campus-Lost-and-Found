import tkinter as tk
from tkinter import messagebox
reports = []
next_id = 1

def add_report():
    global next_id

    item = item_entry.get()
    reg_no = reg_entry.get()
    location = location_entry.get()
    contact = contact_entry.get()
    report_type = type_var.get()
    description = description_entry.get()

    if item == "" or reg_no == "" or location == "" or contact == "":
        messagebox.showerror("Error", "Fill all fields")
        return

    report = {
        "ID": next_id,
        "Type": report_type,
        "Item": item,
        "Reg No": reg_no,
        "Location": location,
        "Contact": contact,
        "Description": description
    }

    reports.append(report)
    next_id += 1

    show_reports()
    clear_form()
    messagebox.showinfo("Success", "Report added")

def show_reports():
    report_list.delete(0, tk.END)

    for report in reports:
        text = (
            str(report["ID"]) + " | " +
            report["Type"] + " | " +
            report["Item"] + " | Reg No: " +
            report["Reg No"] + " | " +
            report["Location"] + " | " +
            report["Contact"]
        )
        report_list.insert(tk.END, text)

def search_report():
    search = search_entry.get().lower()
    report_list.delete(0, tk.END)

    for report in reports:
        if (search in report["Item"].lower()
            or search in report["Type"].lower()
            or search in report["Location"].lower()):

            text = (
                str(report["ID"]) + " | " +
                report["Type"] + " | " +
                report["Item"] + " | Reg No: " +
                report["Reg No"] + " | " +
                report["Location"] + " | " +
                report["Contact"]
            )
            report_list.insert(tk.END, text)

    if report_list.size() == 0:
        messagebox.showinfo("Search", "No report found")

def delete_report():
    report_id = id_entry.get()

    if not report_id.isdigit():
        messagebox.showerror("Error", "Enter a valid Report ID")
        return

    for report in reports:
        if report["ID"] == int(report_id):
            reports.remove(report)
            show_reports()
            id_entry.delete(0, tk.END)
            messagebox.showinfo("Success", "Report deleted")
            return

    messagebox.showerror("Error", "Report ID not found")

def clear_form():
    item_entry.delete(0, tk.END)
    reg_entry.delete(0, tk.END)
    location_entry.delete(0, tk.END)
    contact_entry.delete(0, tk.END)
    description_entry.delete(0, tk.END)
    type_var.set("Lost")

def reset_search():
    search_entry.delete(0, tk.END)
    show_reports()

root = tk.Tk()
root.title("Lost and Found Management System")
root.geometry("850x650")
root.configure(bg="#f0f4f8")

title = tk.Label(
    root,
    text="Lost and Found Management System",
    font=("Times New Roman", 20, "bold"),
    bg="#17365d",
    fg="white",
    pady=12
)
title.pack(fill="x")

form = tk.Frame(root, bg="#f0f4f8")
form.pack(pady=10)

tk.Label(form, text="Report Type:", bg="#f0f4f8").grid(row=0, column=0, sticky="w", pady=4)
type_var = tk.StringVar(value="Lost")
tk.OptionMenu(form, type_var, "Lost", "Found").grid(row=0, column=1, sticky="w")

tk.Label(form, text="Item Name:", bg="#f0f4f8").grid(row=1, column=0, sticky="w", pady=4)
item_entry = tk.Entry(form, width=35)
item_entry.grid(row=1, column=1)

tk.Label(form, text="Registration Number:", bg="#f0f4f8").grid(row=2, column=0, sticky="w", pady=4)
reg_entry = tk.Entry(form, width=35)
reg_entry.grid(row=2, column=1)

tk.Label(form, text="Location:", bg="#f0f4f8").grid(row=3, column=0, sticky="w", pady=4)
location_entry = tk.Entry(form, width=35)
location_entry.grid(row=3, column=1)

tk.Label(form, text="Contact:", bg="#f0f4f8").grid(row=4, column=0, sticky="w", pady=4)
contact_entry = tk.Entry(form, width=35)
contact_entry.grid(row=4, column=1)

tk.Label(form, text="Description:", bg="#f0f4f8").grid(row=5, column=0, sticky="w", pady=4)
description_entry = tk.Entry(form, width=35)
description_entry.grid(row=5, column=1)

tk.Button(
    form, text="Add Report", command=add_report,
    bg="#198754", fg="white", width=15
).grid(row=6, column=0, pady=10)

tk.Button(
    form, text="Clear Form", command=clear_form,
    bg="#6c757d", fg="white", width=15
).grid(row=6, column=1, sticky="w", pady=10)

tk.Label(
    root, text="Search Reports",
    font=("Times New Roman", 14, "bold"),
    bg="#f0f4f8"
).pack()

search_frame = tk.Frame(root, bg="#f0f4f8")
search_frame.pack(pady=5)

search_entry = tk.Entry(search_frame, width=30)
search_entry.pack(side="left", padx=5)

tk.Button(
    search_frame, text="Search",
    command=search_report, bg="#0d6efd", fg="white"
).pack(side="left", padx=3)

tk.Button(
    search_frame, text="Show All",
    command=reset_search
).pack(side="left", padx=3)

tk.Label(
    root, text="All Reports",
    font=("Times New Roman", 14, "bold"),
    bg="#f0f4f8"
).pack(pady=5)

report_list = tk.Listbox(root, width=110, height=10)
report_list.pack(padx=10, fill="x")

delete_frame = tk.Frame(root, bg="#f0f4f8")
delete_frame.pack(pady=10)

tk.Label(delete_frame, text="Report ID:", bg="#f0f4f8").pack(side="left")

id_entry = tk.Entry(delete_frame, width=10)
id_entry.pack(side="left", padx=5)

tk.Button(
    delete_frame, text="Delete Report",
    command=delete_report, bg="#dc3545", fg="white"
).pack(side="left")

root.mainloop()
