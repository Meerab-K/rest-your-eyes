import os
import sys

# function to get the full path for the icon file
def resource_path(filename):
    base_path = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_path, filename)

## --------------------------------------------------
# Code for the application

import tkinter as tk
from tkinter import messagebox
import winsound

TWENTY_MINS = 1200
TWENTY_SECS = 20

def main():
    global root, heading, timer_label, remaining_work_time, remaining_break_time

    root = tk.Tk()

    # Keep the window above all other open applications
    root.attributes("-topmost", True)

    root.title("Rest Your Eyes")
    root.geometry("280x180")
    root.iconbitmap(resource_path("icon.ico"))

    # Background pattern
    canvas = tk.Canvas(root, bg="white", highlightthickness=0)
    canvas.place(x=0, y=0, relwidth=1, relheight=1)
    
    # Draw a polka dot pattern
    for x in range(5, 280, 20):
        for y in range(5, 200, 20):
            canvas.create_oval(
                x, y, x + 5, y + 5,
                fill="#EBC4FF",
                outline=""
            )


    heading = tk.Label(
        root,
        text="",
        font=("MyFont", 20),
        bg="#F8EAFF"
    )
    heading.pack(pady=10)

    # Countdown
    timer_label = tk.Label(
        root,
        text="",
        font=("MyFont", 80, "bold"),
        fg="#6B007D",
        bg="#F8EAFF"
    )
    timer_label.pack()

    remaining_work_time = TWENTY_MINS
    remaining_break_time = TWENTY_SECS

    workCountdown()

    root.mainloop()

def workCountdown():
    global remaining_work_time

    if remaining_work_time > 0:
        mins, secs = divmod(remaining_work_time, 60)

        timer = '{:02d}:{:02d}'.format(mins, secs)

        timer_label.config(text=timer)
        heading.config(text="Screen Time")

        remaining_work_time -= 1

        root.after(1000, workCountdown)
    else:
        shake_window()

        messagebox.showinfo("Time to Rest Your Eyes!", "Look away from your screen for 20 secs at something 20 feet away! (^ᴗ^)")

        breakCountdown()

def breakCountdown():
    global remaining_work_time, remaining_break_time
    
    if remaining_break_time > 0:
        mins, secs = divmod(remaining_break_time, 60)

        timer = '{:02d}:{:02d}'.format(mins, secs)

        timer_label.config(text=timer)
        heading.config(text="Rest Your Eyes")

        remaining_break_time -= 1
        root.after(1000, breakCountdown)
    else:
        remaining_work_time = TWENTY_MINS
        remaining_break_time = TWENTY_SECS

        shake_window()
        messagebox.showinfo("Back to Work!", "(^o^)/ Your eyes got their rest! Time to get back to work!")
        workCountdown()

# function to make the application window shake
def shake_window():
    x = root.winfo_x()
    y = root.winfo_y()

    offsets = [0, -10, 10, -10, 10, -5, 5, 0]

    def shake(i=0):
        if i < len(offsets):
            root.geometry(f"+{x + offsets[i]}+{y}")
            root.after(50, lambda: shake(i + 1))

    shake()

if __name__ == "__main__":
    main()