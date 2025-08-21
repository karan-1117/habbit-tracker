import customtkinter as ctk
from tkinter import messagebox, simpledialog
from constants import SECURITY_QUESTIONS
from user_data import load_users, save_users
from habit_app import start_app
import hashlib

# ---------- Utility functions ----------
def hash_text(text: str) -> str:
    """Return SHA-256 hex digest of the given text (handles None)."""
    if text is None:
        text = ""
    return hashlib.sha256(text.encode('utf-8')).hexdigest()

def center_window(win, width: int, height: int):
    win.update_idletasks()
    screen_width = win.winfo_screenwidth()
    screen_height = win.winfo_screenheight()
    x = (screen_width // 2) - (width // 2)
    y = (screen_height // 2) - (height // 2)
    win.geometry(f"{width}x{height}+{x}+{y}")

# Load users data
users = load_users()

# ---------- Login UI ----------
def login_page():
    ctk.set_appearance_mode("dark")   # "light" | "dark" | "system"
    ctk.set_default_color_theme("blue")  # "blue" | "green" | "dark-blue"

    login_win = ctk.CTk()
    login_win.title("Login")
    WIDTH, HEIGHT = 400, 300
    center_window(login_win, WIDTH, HEIGHT)

    login_win.grid_columnconfigure(0, weight=1)
    login_win.grid_columnconfigure(1, weight=2)

    # Heading
    ctk.CTkLabel(login_win, text="🔑 Habit Tracker Login", font=("Arial Rounded MT Bold", 20)).grid(
        row=0, column=0, columnspan=2, pady=(15, 10)
    )

    user_var = ctk.StringVar()
    pass_var = ctk.StringVar()
    show_pass_var = ctk.BooleanVar(value=False)

    def try_login():
        username = user_var.get().strip()
        password = pass_var.get()
        if not username or not password:
            messagebox.showwarning("Missing", "Enter username and password")
            return
        if username in users and users[username].get("password") == hash_text(password):
            login_win.destroy()
            start_app(username)
        else:
            messagebox.showerror("Login Failed", "Invalid username or password")

    def open_register():
        login_win.destroy()
        register_page()

    def forget_password():
        username = simpledialog.askstring("Forget Password", "Enter your username:")
        if not username:
            return
        username = username.strip()
        if username not in users:
            messagebox.showerror("Error", "Username not found.")
            return

        max_attempts = 3
        attempt = 0
        success = False
        while attempt < max_attempts and not success:
            attempt += 1
            all_correct = True
            for i in range(len(SECURITY_QUESTIONS)):
                ans = simpledialog.askstring("Security Question", SECURITY_QUESTIONS[i])
                if ans is None:
                    all_correct = False
                    break
                if hash_text(ans.lower().strip()) != users[username]["answers"][i]:
                    all_correct = False
                    break
            if all_correct:
                success = True
                break
            else:
                if attempt < max_attempts:
                    messagebox.showwarning("Try again", f"Incorrect answers. You have {max_attempts - attempt} attempts left.")

        if success:
            while True:
                new_pass = simpledialog.askstring("Reset Password", "Enter new password:", show='*')
                if new_pass is None:
                    return
                confirm = simpledialog.askstring("Reset Password", "Confirm new password:", show='*')
                if confirm is None:
                    return
                if new_pass != confirm:
                    messagebox.showwarning("Mismatch", "Passwords do not match. Try again.")
                    continue
                if len(new_pass) < 4:
                    messagebox.showwarning("Weak", "Please enter a password with at least 4 characters.")
                    continue
                users[username]["password"] = hash_text(new_pass)
                save_users(users)
                messagebox.showinfo("Success", "Password changed successfully.")
                return
        else:
            messagebox.showerror("Failed", "Incorrect answers. Cannot reset password.")

    # Widgets
    ctk.CTkLabel(login_win, text="👤 Username:", font=("Arial", 14)).grid(row=1, column=0, padx=12, pady=12, sticky="e")
    ctk.CTkEntry(login_win, textvariable=user_var, width=200, corner_radius=10).grid(row=1, column=1, padx=12, pady=12, sticky="we")

    ctk.CTkLabel(login_win, text="🔒 Password:", font=("Arial", 14)).grid(row=2, column=0, padx=12, pady=6, sticky="e")
    pass_entry = ctk.CTkEntry(login_win, textvariable=pass_var, show="*", width=200, corner_radius=10)
    pass_entry.grid(row=2, column=1, padx=12, pady=6, sticky="we")

    show_cb = ctk.CTkCheckBox(login_win, text="Show Password", variable=show_pass_var,
                              command=lambda: pass_entry.configure(show="" if show_pass_var.get() else "*"))
    show_cb.grid(row=3, column=1, padx=12, pady=4, sticky="w")

    ctk.CTkButton(login_win, text="🚀 Login", command=try_login, fg_color="#4CAF50", hover_color="#45a049",
                  corner_radius=12, font=("Arial", 15)).grid(row=4, column=0, columnspan=2, pady=15, padx=12, sticky="we")

    btn_frame = ctk.CTkFrame(login_win, fg_color="transparent")
    btn_frame.grid(row=5, column=0, columnspan=2, pady=6, padx=12, sticky="we")
    btn_frame.grid_columnconfigure(0, weight=1)
    btn_frame.grid_columnconfigure(1, weight=1)

    ctk.CTkButton(btn_frame, text="📝 Register", command=open_register, fg_color="#2196F3", hover_color="#1976D2",
                  corner_radius=12).grid(row=0, column=0, padx=6, sticky="we")
    ctk.CTkButton(btn_frame, text="❓ Forgot Password", command=forget_password, fg_color="#f44336", hover_color="#c62828",
                  corner_radius=12).grid(row=0, column=1, padx=6, sticky="we")

    login_win.mainloop()

# ---------- Register UI ----------
def register_page():
    reg_win = ctk.CTk()
    reg_win.title("Register")
    WIDTH, HEIGHT = 460, 480
    center_window(reg_win, WIDTH, HEIGHT)

    reg_win.grid_columnconfigure(0, weight=1)
    reg_win.grid_columnconfigure(1, weight=2)

    ctk.CTkLabel(reg_win, text="🆕 Create Account", font=("Arial Rounded MT Bold", 20)).grid(
        row=0, column=0, columnspan=2, pady=(15, 10)
    )

    user_var = ctk.StringVar()
    pass_var = ctk.StringVar()
    pass2_var = ctk.StringVar()
    a_vars = [ctk.StringVar(), ctk.StringVar(), ctk.StringVar()]
    show_pass_var = ctk.BooleanVar(value=False)

    def do_register():
        username = user_var.get().strip()
        password = pass_var.get()
        password2 = pass2_var.get()
        answers = [a.get().strip() for a in a_vars]

        if not (username and password and password2 and all(answers)):
            messagebox.showwarning("Invalid", "Fill all fields.")
            return
        if password != password2:
            messagebox.showwarning("Mismatch", "Passwords do not match.")
            return
        if username in users:
            messagebox.showwarning("Exists", "Username already exists.")
            return

        users[username] = {
            "password": hash_text(password),
            "questions": SECURITY_QUESTIONS,
            "answers": [hash_text(a.lower().strip()) for a in answers]
        }
        save_users(users)
        messagebox.showinfo("Success", "Account created! Please login.")
        reg_win.destroy()
        login_page()

    # Widgets
    ctk.CTkLabel(reg_win, text="👤 Username:", font=("Arial", 14)).grid(row=1, column=0, padx=12, pady=8, sticky="e")
    ctk.CTkEntry(reg_win, textvariable=user_var, corner_radius=10).grid(row=1, column=1, padx=12, pady=8, sticky="we")

    ctk.CTkLabel(reg_win, text="🔒 Password:", font=("Arial", 14)).grid(row=2, column=0, padx=12, pady=6, sticky="e")
    pass_entry = ctk.CTkEntry(reg_win, textvariable=pass_var, show="*", corner_radius=10)
    pass_entry.grid(row=2, column=1, padx=12, pady=6, sticky="we")

    ctk.CTkLabel(reg_win, text="✅ Confirm Password:", font=("Arial", 14)).grid(row=3, column=0, padx=12, pady=6, sticky="e")
    pass2_entry = ctk.CTkEntry(reg_win, textvariable=pass2_var, show="*", corner_radius=10)
    pass2_entry.grid(row=3, column=1, padx=12, pady=6, sticky="we")

    show_cb = ctk.CTkCheckBox(reg_win, text="Show Passwords", variable=show_pass_var,
                              command=lambda: [pass_entry.configure(show="" if show_pass_var.get() else "*"),
                                               pass2_entry.configure(show="" if show_pass_var.get() else "*")])
    show_cb.grid(row=4, column=1, padx=12, pady=4, sticky="w")

    base_row = 5
    for i, q in enumerate(SECURITY_QUESTIONS):
        ctk.CTkLabel(reg_win, text=q, font=("Arial", 13)).grid(row=base_row + (i * 2), column=0, padx=12, pady=4, sticky="ne")
        ctk.CTkEntry(reg_win, textvariable=a_vars[i], corner_radius=10).grid(row=base_row + (i * 2), column=1, padx=12, pady=4, sticky="we")

    ctk.CTkButton(reg_win, text="✅ Register", command=do_register, fg_color="#4CAF50", hover_color="#45a049",
                  corner_radius=12, font=("Arial", 15)).grid(row=base_row + 6, column=0, columnspan=2, pady=20, padx=12, sticky="we")

    reg_win.mainloop()

if __name__ == '__main__':
    login_page()

