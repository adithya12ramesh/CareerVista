import tkinter as tk
from tkinter import ttk
def create_gradient(canvas, width, height, start_color, end_color):
    r1, g1, b1 = canvas.winfo_rgb(start_color)
    r2, g2, b2 = canvas.winfo_rgb(end_color)
    r_ratio = float(r2 - r1) / height
    g_ratio = float(g2 - g1) / height
    b_ratio = float(b2 - b1) / height
    for i in range(height):
        nr = int(r1 + (r_ratio * i))
        ng = int(g1 + (g_ratio * i))
        nb = int(b1 + (b_ratio * i))
        color = f'#{nr//256:02x}{ng//256:02x}{nb//256:02x}'
        canvas.create_line(0, i, width, i, fill=color)
def main():
    root = tk.Tk()
    root.title("CareerVista - Login")
    root.attributes('-fullscreen', True)
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    canvas = tk.Canvas(root, width=screen_width, height=screen_height, highlightthickness=0)
    canvas.pack(fill=tk.BOTH, expand=True)
    create_gradient(canvas, screen_width, screen_height, '#003366', '#66ccff')
    canvas.create_arc(50, 50, 350, 350, start=0, extent=180, fill='#cce6ff', outline='')
    canvas.create_arc(screen_width - 400, 100, screen_width - 100, 400, start=180, extent=180, fill='#99ccff', outline='')
    canvas.create_arc(200, screen_height - 300, 500, screen_height - 50, start=90, extent=180, fill='#b3d9ff', outline='')
    canvas.create_arc(screen_width - 500, screen_height - 250, screen_width - 200, screen_height - 50, start=270, extent=180, fill='#cce6ff', outline='')
    canvas.create_text(screen_width // 2, screen_height * 0.18, text="CareerVista", font=('Helvetica', 48, 'bold'), fill='white', anchor=tk.CENTER)
    login_frame = tk.Frame(root, bg='#ffffff', bd=2, relief=tk.RIDGE)
    login_frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER, width=400, height=250)
    username_label = tk.Label(login_frame, text="Username:", font=('Arial', 14), bg='#ffffff')
    username_label.pack(pady=(20, 5))
    username_entry = tk.Entry(login_frame, font=('Arial', 14), width=30)
    username_entry.pack(pady=(0, 10))
    password_label = tk.Label(login_frame, text="Password:", font=('Arial', 14), bg='#ffffff')
    password_label.pack(pady=(10, 5))
    password_entry = tk.Entry(login_frame, font=('Arial', 14), width=30, show='*')
    password_entry.pack(pady=(0, 20))
    buttons_frame = tk.Frame(login_frame, bg='#ffffff')
    buttons_frame.pack()
    login_button = tk.Button(buttons_frame, text="Login", font=('Arial', 14, 'bold'), bg='#007acc', fg='white', width=10, command=lambda: print("Login clicked"))
    login_button.pack(side=tk.LEFT, padx=10)
    signup_button = tk.Button(buttons_frame, text="Sign Up", font=('Arial', 14, 'bold'), bg='#28a745', fg='white', width=10, command=lambda: print("Sign Up clicked"))
    signup_button.pack(side=tk.RIGHT, padx=10)
    root.mainloop()
if __name__ == "__main__":
    main()
