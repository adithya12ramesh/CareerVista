import os
import tkinter as tk
from tkinter import messagebox
import mysql.connector
from dotenv import load_dotenv
load_dotenv()
DB_CONFIG = {"host": os.environ.get("DB_HOST", "localhost"), "user": os.environ.get("DB_USER", "root"), "password": os.environ.get("DB_PASSWORD", ""), "database": os.environ.get("DB_NAME", "career_vista")}
ASSETS_DIR = os.path.join(os.path.dirname(__file__), "assets", "avatars")
root = tk.Tk()
root.title("CareerVista - User Profile Creation")
root.attributes('-fullscreen', True)
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()
top_bar = tk.Frame(root, bg='lightblue', height=50)
top_bar.pack(fill=tk.X, side=tk.TOP)
title_label = tk.Label(root, text="CareerVista - User Profile Creation", font=("Arial", 24, "bold"), bg='white')
title_label.pack(pady=50)
profile_frame = tk.Frame(root, bg='white')
profile_frame.pack(pady=20)
profile_label = tk.Label(profile_frame, text="Select Profile Picture:", font=("Arial", 16))
profile_label.pack()
selected_profile = tk.StringVar()
selected_profile.set("avatar1")
images = {}
image_files = ['avatar1.png', 'avatar2.png', 'avatar3.png', 'avatar4.png', 'avatar5.png']
for img_file in image_files:
    path = os.path.join(ASSETS_DIR, img_file)
    if os.path.exists(path):
        images[img_file] = tk.PhotoImage(file=path).subsample(5, 5)
for img_file in image_files:
    if img_file in images:
        btn = tk.Radiobutton(profile_frame, image=images[img_file], variable=selected_profile, value=img_file.split('.')[0], bg='white', indicatoron=0, width=80, height=80)
        btn.pack(side=tk.LEFT, padx=10)
fields_frame = tk.Frame(root, bg='white')
fields_frame.pack(pady=20, fill=tk.BOTH, expand=True)
fields = [("Age", "age"), ("Geography", "geography"), ("Marital Status", "marital_status"), ("Place of Interest to Work", "work_place"), ("Preferred Climatic Conditions", "climatic_conditions"), ("Current Employment", "current_employment"), ("Other Interests", "other_interests")]
entries = {}
for label, key in fields:
    frame = tk.Frame(fields_frame, bg='white')
    frame.pack(fill=tk.X, padx=20, pady=5)
    lbl = tk.Label(frame, text=label + ":", font=("Arial", 12), bg='white', anchor='w')
    lbl.pack(side=tk.LEFT, padx=10)
    entry = tk.Entry(frame, font=("Arial", 12))
    entry.pack(side=tk.RIGHT, fill=tk.X, expand=True, padx=10)
    entries[key] = entry
hobbies_frame = tk.Frame(fields_frame, bg='white')
hobbies_frame.pack(fill=tk.X, padx=20, pady=5)
hobbies_label = tk.Label(hobbies_frame, text="Number of Hobbies:", font=("Arial", 12), bg='white', anchor='w')
hobbies_label.pack(side=tk.LEFT, padx=10)
hobbies_num_entry = tk.Entry(hobbies_frame, font=("Arial", 12))
hobbies_num_entry.pack(side=tk.RIGHT, fill=tk.X, expand=True, padx=10)
hobbies_entries = []
def create_hobbies_fields():
    try:
        num = int(hobbies_num_entry.get())
        for widget in hobbies_dynamic_frame.winfo_children():
            widget.destroy()
        hobbies_entries.clear()
        for i in range(num):
            frame = tk.Frame(hobbies_dynamic_frame, bg='white')
            frame.pack(fill=tk.X, pady=2)
            lbl = tk.Label(frame, text=f"Hobby {i+1}:", font=("Arial", 10), bg='white', anchor='w')
            lbl.pack(side=tk.LEFT, padx=10)
            entry = tk.Entry(frame, font=("Arial", 10))
            entry.pack(side=tk.RIGHT, fill=tk.X, expand=True, padx=10)
            hobbies_entries.append(entry)
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number for hobbies.")
hobbies_dynamic_frame = tk.Frame(fields_frame, bg='white')
hobbies_dynamic_frame.pack(fill=tk.X, padx=20, pady=5)
tk.Button(hobbies_frame, text="Set", command=create_hobbies_fields).pack(side=tk.RIGHT, padx=10)
passion_frame = tk.Frame(fields_frame, bg='white')
passion_frame.pack(fill=tk.X, padx=20, pady=5)
passion_label = tk.Label(passion_frame, text="Number of Passions:", font=("Arial", 12), bg='white', anchor='w')
passion_label.pack(side=tk.LEFT, padx=10)
passion_num_entry = tk.Entry(passion_frame, font=("Arial", 12))
passion_num_entry.pack(side=tk.RIGHT, fill=tk.X, expand=True, padx=10)
passion_entries = []
def create_passion_fields():
    try:
        num = int(passion_num_entry.get())
        for widget in passion_dynamic_frame.winfo_children():
            widget.destroy()
        passion_entries.clear()
        for i in range(num):
            frame = tk.Frame(passion_dynamic_frame, bg='white')
            frame.pack(fill=tk.X, pady=2)
            lbl = tk.Label(frame, text=f"Passion {i+1}:", font=("Arial", 10), bg='white', anchor='w')
            lbl.pack(side=tk.LEFT, padx=10)
            entry = tk.Entry(frame, font=("Arial", 10))
            entry.pack(side=tk.RIGHT, fill=tk.X, expand=True, padx=10)
            passion_entries.append(entry)
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number for passions.")
passion_dynamic_frame = tk.Frame(fields_frame, bg='white')
passion_dynamic_frame.pack(fill=tk.X, padx=20, pady=5)
tk.Button(passion_frame, text="Set", command=create_passion_fields).pack(side=tk.RIGHT, padx=10)
def submit_profile():
    data = {key: entries[key].get() for key in entries}
    data['profile_picture'] = selected_profile.get()
    data['hobbies'] = [entry.get() for entry in hobbies_entries]
    data['passions'] = [entry.get() for entry in passion_entries]
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        cursor = conn.cursor()
        columns = ['age', 'geography', 'marital_status', 'work_place', 'climatic_conditions', 'current_employment', 'other_interests', 'profile_picture']
        for i in range(len(data['hobbies'])):
            columns.append(f'hobbies{i+1}')
        for i in range(len(data['passions'])):
            columns.append(f'passions{i+1}')
        create_table_query = f"CREATE TABLE IF NOT EXISTS user_profiles ({', '.join([f'{col} VARCHAR(255)' for col in columns])})"
        cursor.execute(create_table_query)
        values = [data['age'], data['geography'], data['marital_status'], data['work_place'], data['climatic_conditions'], data['current_employment'], data['other_interests'], data['profile_picture']]
        values.extend(data['hobbies'])
        values.extend(data['passions'])
        insert_query = f"INSERT INTO user_profiles ({', '.join(columns)}) VALUES ({', '.join(['%s'] * len(values))})"
        cursor.execute(insert_query, values)
        conn.commit()
        conn.close()
        messagebox.showinfo("Success", "Profile created successfully!")
    except mysql.connector.Error as err:
        messagebox.showerror("Database Error", f"Error: {err}")
submit_btn = tk.Button(root, text="Submit", command=submit_profile, font=("Arial", 16), bg='green', fg='white')
submit_btn.pack(pady=20)
if __name__ == "__main__":
    root.mainloop()
