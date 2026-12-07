import os
import sys
import subprocess
import tkinter as tk
from tkinter import messagebox
import mysql.connector
from dotenv import load_dotenv
load_dotenv()
DB_CONFIG = {"host": os.environ.get("DB_HOST", "localhost"), "user": os.environ.get("DB_USER", "root"), "password": os.environ.get("DB_PASSWORD", ""), "database": os.environ.get("DB_NAME", "career_vista")}
def connect_db():
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        return conn
    except mysql.connector.Error as err:
        messagebox.showerror("Database Error", f"Error: {err}")
        return None
def check_username_exists(username):
    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM credentials WHERE username = %s", (username,))
        result = cursor.fetchone()
        conn.close()
        return result is not None
    return False
def verify_password(username, password):
    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        cursor.execute("SELECT password FROM credentials WHERE username = %s", (username,))
        result = cursor.fetchone()
        conn.close()
        return result and result[0] == password
    return False
def insert_user(username, password):
    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        cursor.execute("INSERT INTO credentials (username, password) VALUES (%s, %s)", (username, password))
        conn.commit()
        conn.close()
        return True
    return False
def login():
    username = username_entry.get()
    password = password_entry.get()
    if not username or not password:
        messagebox.showwarning("Input Error", "Please enter both username and password.")
        return
    if not check_username_exists(username):
        messagebox.showerror("Login Failed", "User not registered. Please sign up.")
    elif verify_password(username, password):
        messagebox.showinfo("Login Successful", "Welcome to CareerVista!")
        root.destroy()
        subprocess.run([sys.executable, "main.py"])
    else:
        messagebox.showerror("Login Failed", "Wrong Password, Try Again.")
def signup():
    username = username_entry.get()
    password = password_entry.get()
    if not username or not password:
        messagebox.showwarning("Input Error", "Please enter both username and password.")
        return
    if check_username_exists(username):
        messagebox.showerror("Signup Failed", "Username already exists. Please choose a different one.")
    elif insert_user(username, password):
        messagebox.showinfo("Signup Successful", "Account created successfully!")
        root.destroy()
        subprocess.run([sys.executable, "main.py"])
    else:
        messagebox.showerror("Signup Failed", "Error creating account. Please try again.")
root = tk.Tk()
root.title("CareerVista")
root.attributes('-fullscreen', True)
root.configure(bg="#2c3e50")
title_label = tk.Label(root, text="CareerVista", font=("Helvetica", 38, "bold"), fg="white", bg="#2c3e50")
title_label.pack(pady=40)
card = tk.Frame(root, bg="white", bd=0, relief="flat", highlightthickness=0)
card.place(relx=0.5, rely=0.5, anchor="center")
shadow = tk.Frame(root, bg="#1a252f")
shadow.place(relx=0.5, rely=0.5, anchor="center", x=6, y=6)
card.lift()
form_frame = tk.Frame(card, bg="white", padx=50, pady=40)
form_frame.pack()
username_label = tk.Label(form_frame, text="Username:", font=("Arial", 14), bg="white", fg="#333")
username_label.grid(row=0, column=0, pady=10, sticky="w")
username_entry = tk.Entry(form_frame, font=("Arial", 14), width=25, relief="solid", bd=1)
username_entry.grid(row=0, column=1, pady=10, padx=10)
password_label = tk.Label(form_frame, text="Password:", font=("Arial", 14), bg="white", fg="#333")
password_label.grid(row=1, column=0, pady=10, sticky="w")
password_entry = tk.Entry(form_frame, show="*", font=("Arial", 14), width=25, relief="solid", bd=1)
password_entry.grid(row=1, column=1, pady=10, padx=10)
button_frame = tk.Frame(form_frame, bg="white")
button_frame.grid(row=2, column=0, columnspan=2, pady=30)
def on_enter(e):
    e.widget['background'] = "#1abc9c"
    e.widget['fg'] = "white"
def on_leave(e):
    e.widget['background'] = "#16a085"
    e.widget['fg'] = "white"
login_button = tk.Button(button_frame, text="Log In", command=login, font=("Arial", 13, "bold"), bg="#16a085", fg="white", activebackground="#1abc9c", width=12, bd=0)
login_button.grid(row=0, column=0, padx=15)
login_button.bind("<Enter>", on_enter)
login_button.bind("<Leave>", on_leave)
signup_button = tk.Button(button_frame, text="Sign Up", command=signup, font=("Arial", 13, "bold"), bg="#2980b9", fg="white", activebackground="#3498db", width=12, bd=0)
signup_button.grid(row=0, column=1, padx=15)
exit_button = tk.Button(root, text="Exit", command=root.destroy, font=("Arial", 13, "bold"), bg="#c0392b", fg="white", activebackground="#e74c3c", width=10, bd=0)
exit_button.pack(side="bottom", pady=30)
if __name__ == "__main__":
    root.mainloop()
