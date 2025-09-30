# ------------------- libraries ---------------------------
import customtkinter as ctk


# ------------------------ Body ----------------------------------
# Set appearance mode and default color theme
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


def center_window(window):
    screen_width = window.winfo_screenwidth()
    screen_height = window.winfo_screenheight()
    x = (screen_width - window.winfo_reqwidth()) // 2
    y = (screen_height - window.winfo_reqheight()) // 4
    window.geometry(f"+{x}+{y}")


# Create the main window
app = ctk.CTk()
center_window(app) # Create and centeralize the window
app.title("Calcualtor") # Set title to window
app.geometry("420x400")
app.configure(fg_color="#DDF4E7") # A background color for the screen
app.resizable(width=False, height=False)  # do not Allow resizing


# Make an entry as an Input screen
screen = ctk.CTkEntry(app, 
                      width=400,
                      height=60, 
                      corner_radius=5, 
                      border_width=0, 
                      border_color="black",
                      fg_color="white", 
                      text_color="#1B3C53",
                      font=("Arial", 50, "bold"))
screen.grid(row=0, column=0, columnspan=4, pady=10, padx= 5)


# ------------------------------- Functions ----------------------------------
def add_to_screen(char):
    """Append char to the entry widget."""
    current = screen.get()               # get current text, reads what’s in your entry.
    screen.delete(0, "end")               # clear entry
    screen.insert(0, current + char)      # insert new text at end


def clear_screen():
    """Clear the entry widget."""
    screen.delete(0, "end")


def back_space():
    """Remove the last character from the entry widget."""
    current = screen.get()            # read text
    screen.delete(0, "end")            # clear entry
    screen.insert(0, current[:-1])     # insert everything except last char


def calculate():
    try:
        expression = screen.get()
        # Replace custom symbols with Python math
        expression = expression.replace('^', '**')
        expression = expression.replace('sqrt', 'math.sqrt')
        
        # Use eval with math module available
        result = eval(expression, {"math": __import__('math')})
        screen.delete(0, "end")
        screen.insert(0, str(result))
    except Exception as e:
        screen.delete(0, "end")
        screen.insert(0, "Error")


# ---------------------------- buttons ------------------------------
# Button settings
btn_width= 90
btn_height = 50
btn_redius = 15


# Buttons
button_specs = [
    ("C", 1, 0, "#FE7743", clear_screen),
    ("^", 1, 1, "#67C090", lambda: add_to_screen("^")),
    ("sqrt", 1, 2, "#67C090", lambda: add_to_screen("sqrt(")),
    ("<==", 1, 3, "#FE7743", back_space),
    ("(", 2, 0, "#67C090", lambda: add_to_screen("(")),
    (")", 2, 1, "#67C090", lambda: add_to_screen(")")),
    ("^2", 2, 2, "#67C090", lambda: add_to_screen("^2")),
    ("/", 2, 3, "#67C090", lambda: add_to_screen("/")),
    ("1", 3, 0, "#26667F", lambda: add_to_screen("1")),
    ("2", 3, 1, "#26667F", lambda: add_to_screen("2")),
    ("3", 3, 2, "#26667F", lambda: add_to_screen("3")),
    ("*", 3, 3, "#67C090", lambda: add_to_screen("*")),
    ("4", 4, 0, "#26667F", lambda: add_to_screen("4")),
    ("5", 4, 1, "#26667F", lambda: add_to_screen("5")),
    ("6", 4, 2, "#26667F", lambda: add_to_screen("6")),
    ("+", 4, 3, "#67C090", lambda: add_to_screen("+")),
    ("7", 5, 0, "#26667F", lambda: add_to_screen("7")),
    ("8", 5, 1, "#26667F", lambda: add_to_screen("8")),
    ("9", 5, 2, "#26667F", lambda: add_to_screen("9")),
    ("-", 5, 3, "#67C090", lambda: add_to_screen("-")),
    ("0", 6, 0, "#26667F", lambda: add_to_screen("0")),
    ("000", 6, 1, "#26667F", lambda: add_to_screen("000")),
    (".", 6, 2, "#26667F", lambda: add_to_screen(".")),
    ("=", 6, 3, "#67C090", lambda: calculate()),
]


# Creating buttons with loop, It is more optimized and more fixable
for text, r, c, color, cmd in button_specs:
    btn = ctk.CTkButton(
        app,
        width=btn_width,
        height=btn_height,
        corner_radius=btn_redius,
        font=("Arial", 35, "bold"),
        fg_color=color,
        text=text,
        command=cmd
    )
    btn.grid(row=r, column=c, padx=1, pady=1)


# Run the application
app.mainloop()
