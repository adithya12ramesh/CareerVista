import os
import tkinter as tk
from tkinter import messagebox
import mysql.connector
from dotenv import load_dotenv
load_dotenv()
DB_CONFIG = {"host": os.environ.get("DB_HOST", "localhost"), "user": os.environ.get("DB_USER", "root"), "password": os.environ.get("DB_PASSWORD", ""), "database": os.environ.get("DB_NAME", "career_vista")}
def connect_db():
    return mysql.connector.connect(**DB_CONFIG)
def insert_data():
    name = entry_name.get()
    age = entry_age.get()
    passion = entry_passion.get()
    subjects = entry_subjects.get()
    hobbies = entry_hobbies.get()
    location = entry_location.get()
    if not (name and age and passion and subjects and hobbies and location):
        messagebox.showerror("Error", "All fields are required!")
        return
    try:
        conn = connect_db()
        cursor = conn.cursor()
        sql = "INSERT INTO students (name, age, passion, subjects, hobbies, location) VALUES (%s, %s, %s, %s, %s, %s)"
        values = (name, age, passion, subjects, hobbies, location)
        cursor.execute(sql, values)
        conn.commit()
        conn.close()
        messagebox.showinfo("Success", "Student data inserted successfully (career will be predicted later)!")
        clear_fields()
    except Exception as e:
        messagebox.showerror("Database Error", str(e))
def clear_fields():
    entry_name.delete(0, tk.END)
    entry_age.delete(0, tk.END)
    entry_passion.delete(0, tk.END)
    entry_subjects.delete(0, tk.END)
    entry_hobbies.delete(0, tk.END)
    entry_location.delete(0, tk.END)
root = tk.Tk()
root.title("CareerVista - Student Entry")
root.geometry("400x400")
tk.Label(root, text="Name").pack()
entry_name = tk.Entry(root, width=40)
entry_name.pack()
tk.Label(root, text="Age").pack()
entry_age = tk.Entry(root, width=40)
entry_age.pack()
tk.Label(root, text="Passion").pack()
entry_passion = tk.Entry(root, width=40)
entry_passion.pack()
tk.Label(root, text="Subjects").pack()
entry_subjects = tk.Entry(root, width=40)
entry_subjects.pack()
tk.Label(root, text="Hobbies").pack()
entry_hobbies = tk.Entry(root, width=40)
entry_hobbies.pack()
tk.Label(root, text="Location").pack()
entry_location = tk.Entry(root, width=40)
entry_location.pack()
tk.Button(root, text="Submit", command=insert_data, bg="green", fg="white").pack(pady=10)
tk.Button(root, text="Clear", command=clear_fields).pack()
root.mainloop()
