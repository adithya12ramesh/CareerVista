import os
import tkinter as tk
from PIL import Image, ImageTk
ASSETS_DIR = os.path.join(os.path.dirname(__file__), "assets")
root = tk.Tk()
root.title("Display Image")
root.geometry("1043x550")
image = Image.open(os.path.join(ASSETS_DIR, "login_mockup_bw.png"))
photo = ImageTk.PhotoImage(image)
label = tk.Label(root, image=photo)
label.pack()
root.mainloop()
