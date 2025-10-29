import customtkinter as ctk
from tkinter import messagebox
from database import Database

class AuthWindow:
    def __init__(self):
        self.db = Database()
        self.window = ctk.CTk()
        self.window.title("Student Management System - Login")
        self.window.geometry("400x650")
        self.window.resizable(False, False)
        
        # Set theme
        ctk.set_appearance_mode("light")
        ctk.set_default_color_theme("blue")
        
        self.setup_ui()
        self.current_user = None
    
    def setup_ui(self):
    # Main frame
        main_frame = ctk.CTkFrame(self.window)
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
    
    # Title
        title_label = ctk.CTkLabel(main_frame, text="Student Management System", 
                               font=ctk.CTkFont(size=24, weight="bold"))
        title_label.pack(pady=(30, 40))
    
    # Login/Signup toggle
        self.auth_mode = ctk.StringVar(value="login")
    
        mode_frame = ctk.CTkFrame(main_frame)
        mode_frame.pack(pady=(0, 30))
    
        login_btn = ctk.CTkRadioButton(mode_frame, text="Login", variable=self.auth_mode, 
                                   value="login", command=self.toggle_mode)
        login_btn.pack(side="left", padx=10, pady=10)
    
        signup_btn = ctk.CTkRadioButton(mode_frame, text="Sign Up", variable=self.auth_mode, 
                                    value="signup", command=self.toggle_mode)
        signup_btn.pack(side="left", padx=10, pady=10)
    
    # Form frame
        self.form_frame = ctk.CTkFrame(main_frame)
        self.form_frame.pack(fill="x", padx=20, pady=20)
    
    # Username
        ctk.CTkLabel(self.form_frame, text="Username:").pack(anchor="w", padx=20, pady=(20, 5))
        self.username_entry = ctk.CTkEntry(self.form_frame, placeholder_text="Enter username")
        self.username_entry.pack(fill="x", padx=20, pady=(0, 15))
    
    # Email (for signup)
        self.email_label = ctk.CTkLabel(self.form_frame, text="Email:")
        self.email_entry = ctk.CTkEntry(self.form_frame, placeholder_text="Enter email")

    # Password
        self.password_label = ctk.CTkLabel(self.form_frame, text="Password:")
        self.password_label.pack(anchor="w", padx=20, pady=(0, 5))
        self.password_entry = ctk.CTkEntry(self.form_frame, placeholder_text="Enter password", show="*")
        self.password_entry.pack(fill="x", padx=20, pady=(0, 30))
    
    # Submit button
        self.submit_btn = ctk.CTkButton(self.form_frame, text="Login", command=self.handle_auth)
        self.submit_btn.pack(pady=(0, 20))

    def toggle_mode(self):
        mode = self.auth_mode.get()
        if mode == "signup":
        # Insert email above the password label for a natural layout
            self.email_label.pack_forget()
            self.email_entry.pack_forget()
            self.email_label.pack(anchor="w", padx=20, pady=(0, 5), before=self.password_label)
            self.email_entry.pack(fill="x", padx=20, pady=(0, 15), before=self.password_label)
            self.submit_btn.configure(text="Sign Up")
        else:
        # Hide email when switching back to login
            self.email_label.pack_forget()
            self.email_entry.pack_forget()
            self.submit_btn.configure(text="Login")
    
    def handle_auth(self):
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()
        
        if not username or not password:
            messagebox.showerror("Error", "Please fill in all fields")
            return
        
        if self.auth_mode.get() == "login":
            success, user = self.db.authenticate_user(username, password)
            if success:
                self.current_user = user
                messagebox.showinfo("Success", "Login successful!")
                self.window.destroy()
            else:
                messagebox.showerror("Error", "Invalid username or password")
        else:
            email = self.email_entry.get().strip()
            if not email:
                messagebox.showerror("Error", "Please enter email")
                return
            
            success, message = self.db.create_user(username, password, email)
            if success:
                messagebox.showinfo("Success", message)
                self.auth_mode.set("login")
                self.toggle_mode()
            else:
                messagebox.showerror("Error", message)
    
    def run(self):
        self.window.mainloop()
        return self.current_user

