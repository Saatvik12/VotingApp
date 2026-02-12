import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import csv
import os
from tkinter.font import Font
import winsound


# This is wear you can add the candidate names and the password to access the results
SPL_CANDIDATES = ["Select", "Candidate 1", "Candidate 2", "Candidate 3"]
ASPL_CANDIDATES = ["Select", "Candidate 1", "Candidate 2", "Candidate 3"]
RESULTS_PASSWORD = "12341815"
CSV_FILE = "votes.csv"
# -----------------------------------------------------

# Create CSV file if not exists to record the votes
if not os.path.exists(CSV_FILE):
    with open(CSV_FILE, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(["SPL", "ASPL"])

# ---------- GUI Setup ----------
root = tk.Tk()
root.title("Election Booth")
root.geometry("1800x1350")
root.resizable(True, True)

style = ttk.Style()
style.theme_use("clam")
style.configure("TLabel", font=("Segoe UI", 30))
style.configure("TButton", font=("Segoe UI", 27), padding=15)
style.configure("TCombobox", font=("Segoe UI", 27))

# ---------- Functions ----------
def submit_vote():
    spl = spl_choice.get()
    aspl = aspl_choice.get()
    
    if spl == "Select" or aspl == "Select":
        messagebox.showwarning("Incomplete", "Please select both SPL and ASPL.")
        return

    with open(CSV_FILE, mode='a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([spl, aspl])

    messagebox.showinfo("Success", "Your vote has been recorded. Next voter may now proceed.")
    winsound.Beep(2500, 500)
    spl_choice.set("Select")
    aspl_choice.set("Select")
    submit_btn.config(state="normal")

#asking for password when viewing results
def view_results():
    password = simpledialog.askstring("Admin Login", "Enter organiser password:", show='*')
    if password != RESULTS_PASSWORD:
        messagebox.showerror("Access Denied", "Incorrect password.")
        return

    with open(CSV_FILE, mode='r') as file:
        reader = csv.reader(file)
        next(reader)  # Skip header
        results = list(reader)

    if not results:
        messagebox.showinfo("Vote Count", "No votes have been cast yet.")
        return

    spl_counts = {}
    aspl_counts = {}
    for row in results:
        spl_counts[row[0]] = spl_counts.get(row[0], 0) + 1
        aspl_counts[row[1]] = aspl_counts.get(row[1], 0) + 1

    result_text = "SPL Results:\n"
    for name, count in spl_counts.items():
        result_text += f"{name}: {count}\n"
    result_text += "\nASPL Results:\n"
    for name, count in aspl_counts.items():
        result_text += f"{name}: {count}\n"

    messagebox.showinfo("Vote Count", result_text)

def reset_votes():
    password = simpledialog.askstring("Admin Login", "Enter organiser password to RESET all votes:", show='*')
    if password != RESULTS_PASSWORD:
        messagebox.showerror("Access Denied", "Incorrect password.")
        return

    confirm = messagebox.askyesno("Confirm", "Are you sure you want to delete all recorded votes?")
    if confirm:
        with open(CSV_FILE, mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(["SPL", "ASPL"])
        messagebox.showinfo("Reset", "All votes have been deleted.")

# ---------- Layout ----------
header = ttk.Label(root, text="Election", font=("Segoe UI", 40, "bold"))
header.pack(pady=20)

frame = ttk.Frame(root, padding=20)
frame.pack()

custom_font = Font(family="Helvetica", size=20, weight="bold")

ttk.Label(frame, text="Vote for SPL:").grid(row=0, column=0, sticky='w', pady=10)
spl_choice = ttk.Combobox(frame, values=SPL_CANDIDATES, state="readonly", width=60,  font=custom_font)
spl_choice.set("Select")
spl_choice.grid(row=0, column=1, padx=60)



ttk.Label(frame, text="Vote for ASPL:").grid(row=1, column=0, sticky='w', pady=10)
aspl_choice = ttk.Combobox(frame, values=ASPL_CANDIDATES, state="readonly", width=60, font=custom_font)
aspl_choice.set("Select")
aspl_choice.grid(row=1, column=1, padx=60)

submit_btn = ttk.Button(root, text="Submit Vote", command=submit_vote)
submit_btn.pack(pady=20)

admin_frame = ttk.Frame(root, padding=10)
admin_frame.pack()

admin_btn = ttk.Button(admin_frame, text="(Organiser) View Results", command=view_results)
admin_btn.grid(row=0, column=0, padx=10)

reset_btn = ttk.Button(admin_frame, text="(Organiser) Reset All Votes", command=reset_votes)
reset_btn.grid(row=0, column=1, padx=10)

# ---------- Start App ----------
root.mainloop()

