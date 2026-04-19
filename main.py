import tkinter
from tkinter import filedialog
import hashlib
from tkinter import messagebox


def hash():
    with open(window.filename, "rb") as f:
        file_bytes = f.read()
        h = hashlib.sha256()
        h.update(file_bytes)
        file_hash = h.hexdigest()
        print(file_hash)
        file_hash_entry.insert(0, file_hash)

def getFilePath():
    window.filename = filedialog.askopenfilename(title="select file to hash")
    print(window.filename)
    file_label = tkinter.Label(frame, text=window.filename, bg="#333333", fg="#FFFFFF", font=("Arial, 12"))
    file_hash_button = tkinter.Button(frame, text="hash", command=hash, bg="#0076B8", fg="#FFFFFF", font=("Arial", 11))
    file_label.grid(row=2, column=0, columnspan=2)
    file_hash_button.grid(row=3, column=0, columnspan=2, pady=10)

def check():
    hash1 = file_hash_entry.get()
    hash2 = check_hash_entry.get()
    if hash1 == hash2:
        messagebox.showinfo("Sucess", "Both hash match.")
        print("Sucess")
    else:
        messagebox.showwarning("Unmatch", "Both hash does not match.")

window = tkinter.Tk()
window.title("HashChecker")
window.config(bg="#333333")
window.geometry('640x440')
frame = tkinter.Frame(window)
frame.config(bg="#333333")
title_label = tkinter.Label(frame, text="Hash Checker", font=("Arial" ,33), bg="#333333", fg="#E30B5D")
file_selection_label = tkinter.Label(frame, text="Select file to hash", bg="#333333", fg="#FFFFFF", font=("Arial" ,11))
file_selection_button = tkinter.Button(frame, text="Open", command=getFilePath, bg="#FF3399", fg="#FFFFFF", font=("Arial", 10))
file_hash_entry = tkinter.Entry(frame)
file_hash_entry.config(width=70, font=("Arial", 12))
enter_hash_label = tkinter.Label(frame, text = "Enter hash to check", bg="#333333", fg="#FFFFFF", font=("Arial", 11))
check_hash_entry = tkinter.Entry(frame, font=("Arial", 12), width=70)
check_button = tkinter.Button(frame, text="Check", command=check, bg="Green", fg="#FFFFFF")



frame.pack()
title_label.grid(row=0,column=0,columnspan=2, sticky="news", pady=20)
file_selection_label.grid(row=1, column=0, pady=10)
file_selection_button.grid(row=1,column=1, pady=10)
file_hash_entry.grid(row=4, column=0, columnspan=2)
enter_hash_label.grid(row=5, column=0, columnspan=2, pady=10)
check_hash_entry.grid(row=6, column=0, columnspan=2)
check_button.grid(row=7, column=0, columnspan=2, pady=10)



window.mainloop()