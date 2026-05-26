import tkinter as tk
from tkinter import font

# ── Counter logic ──────────────────────────────────────────────────────────────
count = 0

def increment():
    """Increase counter by 1 on every button click."""
    global count
    count += 1
    label_count.config(text=str(count))
    animate_button()

def reset():
    """Reset counter back to zero."""
    global count
    count = 0
    label_count.config(text="0")

def animate_button():
    """Quick scale-flash animation on click."""
    btn_click.config(relief="sunken")
    root.after(100, lambda: btn_click.config(relief="flat"))

# ── Window setup ───────────────────────────────────────────────────────────────
root = tk.Tk()
root.title("Click Counter")
root.geometry("420x360")
root.resizable(False, False)
root.configure(bg="#1a1a2e")      # dark navy background

# ── Custom fonts ───────────────────────────────────────────────────────────────
font_title   = font.Font(family="Helvetica", size=18, weight="bold")
font_count   = font.Font(family="Helvetica", size=72, weight="bold")
font_button  = font.Font(family="Helvetica", size=14, weight="bold")
font_reset   = font.Font(family="Helvetica", size=11)

# ── Title ──────────────────────────────────────────────────────────────────────
label_title = tk.Label(
    root,
    text="🖱️  Click Counter",
    font=font_title,
    bg="#1a1a2e",
    fg="#e0e0ff",
)
label_title.pack(pady=(30, 10))

# ── Divider line ───────────────────────────────────────────────────────────────
tk.Frame(root, bg="#3d3d6b", height=2, width=340).pack()

# ── Count display ─────────────────────────────────────────────────────────────
label_count = tk.Label(
    root,
    text="0",
    font=font_count,
    bg="#1a1a2e",
    fg="#7b8cff",        # vibrant indigo/purple
)
label_count.pack(pady=(10, 5))

label_info = tk.Label(
    root,
    text="times clicked",
    font=font.Font(family="Helvetica", size=11),
    bg="#1a1a2e",
    fg="#888aaa",
)
label_info.pack()

# ── Click button ──────────────────────────────────────────────────────────────
btn_click = tk.Button(
    root,
    text="  CLICK ME  ",
    font=font_button,
    bg="#7b8cff",        # indigo accent
    fg="#ffffff",
    activebackground="#5c6ef0",
    activeforeground="#ffffff",
    relief="flat",
    bd=0,
    padx=28,
    pady=12,
    cursor="hand2",
    command=increment,
)
btn_click.pack(pady=(18, 8))

# ── Reset button ──────────────────────────────────────────────────────────────
btn_reset = tk.Button(
    root,
    text="Reset",
    font=font_reset,
    bg="#2e2e50",
    fg="#aaaacc",
    activebackground="#3a3a60",
    activeforeground="#ffffff",
    relief="flat",
    bd=0,
    padx=16,
    pady=7,
    cursor="hand2",
    command=reset,
)
btn_reset.pack()

# ── Run the app ────────────────────────────────────────────────────────────────
root.mainloop()
