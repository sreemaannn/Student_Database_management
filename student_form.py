import customtkinter as ctk
from tkinter import messagebox, filedialog
from PIL import Image, ImageTk
import os
from datetime import datetime

class StudentForm:
    def __init__(self, parent, db, callback=None, student_data=None):
        self.parent = parent
        self.db = db
        self.callback = callback
        self.student_data = student_data
        self.photo_path = None
        
        self.window = ctk.CTkToplevel(parent)
        self.window.title("Add Student" if not student_data else "Edit Student")
        self.window.geometry("800x700")
        self.window.transient(parent)
        self.window.grab_set()
        
        self.setup_ui()
        if student_data:
            self.populate_fields()
    
    def setup_ui(self):
        # Main scrollable frame
        main_frame = ctk.CTkScrollableFrame(self.window)
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Title
        title = "Edit Student" if self.student_data else "Add New Student"
        ctk.CTkLabel(main_frame, text=title, font=ctk.CTkFont(size=20, weight="bold")).pack(pady=(0, 20))
        
        # Photo section
        photo_frame = ctk.CTkFrame(main_frame)
        photo_frame.pack(fill="x", pady=(0, 20))
        
        ctk.CTkLabel(photo_frame, text="Profile Photo:").pack(anchor="w", padx=20, pady=(10, 5))
        
        photo_btn_frame = ctk.CTkFrame(photo_frame)
        photo_btn_frame.pack(fill="x", padx=20, pady=(0, 10))
        
        self.photo_btn = ctk.CTkButton(photo_btn_frame, text="Select Photo", command=self.select_photo)
        self.photo_btn.pack(side="left", padx=(0, 10))
        
        self.photo_label = ctk.CTkLabel(photo_btn_frame, text="No photo selected")
        self.photo_label.pack(side="left")
        
        # Personal Information
        personal_frame = ctk.CTkFrame(main_frame)
        personal_frame.pack(fill="x", pady=(0, 20))
        
        ctk.CTkLabel(personal_frame, text="Personal Information", 
                    font=ctk.CTkFont(size=16, weight="bold")).pack(pady=(10, 15))
        
        # Row 1
        row1 = ctk.CTkFrame(personal_frame)
        row1.pack(fill="x", padx=20, pady=(0, 10))
        
        ctk.CTkLabel(row1, text="Name:").grid(row=0, column=0, sticky="w", padx=(10, 5), pady=5)
        self.name_entry = ctk.CTkEntry(row1, placeholder_text="Full Name")
        self.name_entry.grid(row=0, column=1, sticky="ew", padx=(0, 20), pady=5)
        
        ctk.CTkLabel(row1, text="Student ID:").grid(row=0, column=2, sticky="w", padx=(10, 5), pady=5)
        self.student_id_entry = ctk.CTkEntry(row1, placeholder_text="Student ID")
        self.student_id_entry.grid(row=0, column=3, sticky="ew", padx=(0, 10), pady=5)
        
        row1.grid_columnconfigure(1, weight=1)
        row1.grid_columnconfigure(3, weight=1)
        
        # Row 2
        row2 = ctk.CTkFrame(personal_frame)
        row2.pack(fill="x", padx=20, pady=(0, 10))
        
        ctk.CTkLabel(row2, text="Email:").grid(row=0, column=0, sticky="w", padx=(10, 5), pady=5)
        self.email_entry = ctk.CTkEntry(row2, placeholder_text="Email Address")
        self.email_entry.grid(row=0, column=1, sticky="ew", padx=(0, 20), pady=5)
        
        ctk.CTkLabel(row2, text="Phone:").grid(row=0, column=2, sticky="w", padx=(10, 5), pady=5)
        self.phone_entry = ctk.CTkEntry(row2, placeholder_text="Phone Number")
        self.phone_entry.grid(row=0, column=3, sticky="ew", padx=(0, 10), pady=5)
        
        row2.grid_columnconfigure(1, weight=1)
        row2.grid_columnconfigure(3, weight=1)
        
        # Row 3
        row3 = ctk.CTkFrame(personal_frame)
        row3.pack(fill="x", padx=20, pady=(0, 10))
        
        ctk.CTkLabel(row3, text="Date of Birth:").grid(row=0, column=0, sticky="w", padx=(10, 5), pady=5)
        self.dob_entry = ctk.CTkEntry(row3, placeholder_text="YYYY-MM-DD")
        self.dob_entry.grid(row=0, column=1, sticky="ew", padx=(0, 20), pady=5)
        
        ctk.CTkLabel(row3, text="Gender:").grid(row=0, column=2, sticky="w", padx=(10, 5), pady=5)
        self.gender_var = ctk.StringVar(value="Male")
        self.gender_menu = ctk.CTkOptionMenu(row3, variable=self.gender_var, values=["Male", "Female", "Other"])
        self.gender_menu.grid(row=0, column=3, sticky="ew", padx=(0, 10), pady=5)
        
        row3.grid_columnconfigure(1, weight=1)
        row3.grid_columnconfigure(3, weight=1)
        
        # Academic Information
        academic_frame = ctk.CTkFrame(main_frame)
        academic_frame.pack(fill="x", pady=(0, 20))
        
        ctk.CTkLabel(academic_frame, text="Academic Information", 
                    font=ctk.CTkFont(size=16, weight="bold")).pack(pady=(10, 15))
        
        # Academic Row 1
        acad_row1 = ctk.CTkFrame(academic_frame)
        acad_row1.pack(fill="x", padx=20, pady=(0, 10))
        
        ctk.CTkLabel(acad_row1, text="Class/Section:").grid(row=0, column=0, sticky="w", padx=(10, 5), pady=5)
        self.class_entry = ctk.CTkEntry(acad_row1, placeholder_text="e.g., 10-A")
        self.class_entry.grid(row=0, column=1, sticky="ew", padx=(0, 20), pady=5)
        
        ctk.CTkLabel(acad_row1, text="Enrollment Date:").grid(row=0, column=2, sticky="w", padx=(10, 5), pady=5)
        self.enrollment_entry = ctk.CTkEntry(acad_row1, placeholder_text="YYYY-MM-DD")
        self.enrollment_entry.grid(row=0, column=3, sticky="ew", padx=(0, 10), pady=5)
        
        acad_row1.grid_columnconfigure(1, weight=1)
        acad_row1.grid_columnconfigure(3, weight=1)
        
        # Academic Row 2
        acad_row2 = ctk.CTkFrame(academic_frame)
        acad_row2.pack(fill="x", padx=20, pady=(0, 10))
        
        ctk.CTkLabel(acad_row2, text="Grade:").grid(row=0, column=0, sticky="w", padx=(10, 5), pady=5)
        self.grade_entry = ctk.CTkEntry(acad_row2, placeholder_text="Current Grade")
        self.grade_entry.grid(row=0, column=1, sticky="ew", padx=(0, 20), pady=5)
        
        ctk.CTkLabel(acad_row2, text="Blood Group:").grid(row=0, column=2, sticky="w", padx=(10, 5), pady=5)
        self.blood_var = ctk.StringVar(value="A+")
        self.blood_menu = ctk.CTkOptionMenu(acad_row2, variable=self.blood_var, 
                                          values=["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"])
        self.blood_menu.grid(row=0, column=3, sticky="ew", padx=(0, 10), pady=5)
        
        acad_row2.grid_columnconfigure(1, weight=1)
        acad_row2.grid_columnconfigure(3, weight=1)
        
        # Address
        addr_frame = ctk.CTkFrame(academic_frame)
        addr_frame.pack(fill="x", padx=20, pady=(0, 10))
        
        ctk.CTkLabel(addr_frame, text="Address:").pack(anchor="w", padx=10, pady=(10, 5))
        self.address_entry = ctk.CTkTextbox(addr_frame, height=60)
        self.address_entry.pack(fill="x", padx=10, pady=(0, 10))
        
        # Parent Information
        parent_frame = ctk.CTkFrame(main_frame)
        parent_frame.pack(fill="x", pady=(0, 20))
        
        ctk.CTkLabel(parent_frame, text="Parent/Guardian Information", 
                    font=ctk.CTkFont(size=16, weight="bold")).pack(pady=(10, 15))
        
        # Parent Row 1
        parent_row1 = ctk.CTkFrame(parent_frame)
        parent_row1.pack(fill="x", padx=20, pady=(0, 10))
        
        ctk.CTkLabel(parent_row1, text="Parent Name:").grid(row=0, column=0, sticky="w", padx=(10, 5), pady=5)
        self.parent_name_entry = ctk.CTkEntry(parent_row1, placeholder_text="Parent/Guardian Name")
        self.parent_name_entry.grid(row=0, column=1, sticky="ew", padx=(0, 20), pady=5)
        
        ctk.CTkLabel(parent_row1, text="Parent Contact:").grid(row=0, column=2, sticky="w", padx=(10, 5), pady=5)
        self.parent_contact_entry = ctk.CTkEntry(parent_row1, placeholder_text="Parent Phone")
        self.parent_contact_entry.grid(row=0, column=3, sticky="ew", padx=(0, 10), pady=5)
        
        parent_row1.grid_columnconfigure(1, weight=1)
        parent_row1.grid_columnconfigure(3, weight=1)
        
        # Emergency Contact
        emergency_frame = ctk.CTkFrame(parent_frame)
        emergency_frame.pack(fill="x", padx=20, pady=(0, 10))
        
        ctk.CTkLabel(emergency_frame, text="Emergency Contact:").pack(anchor="w", padx=10, pady=(10, 5))
        self.emergency_entry = ctk.CTkEntry(emergency_frame, placeholder_text="Emergency Contact Number")
        self.emergency_entry.pack(fill="x", padx=10, pady=(0, 10))
        
        # Buttons
        btn_frame = ctk.CTkFrame(main_frame)
        btn_frame.pack(fill="x", pady=20)
        
        save_btn = ctk.CTkButton(btn_frame, text="Save Student", command=self.save_student)
        save_btn.pack(side="left", padx=(20, 10), pady=10)
        
        cancel_btn = ctk.CTkButton(btn_frame, text="Cancel", command=self.window.destroy)
        cancel_btn.pack(side="right", padx=(10, 20), pady=10)
    
    def select_photo(self):
        file_path = filedialog.askopenfilename(
            title="Select Profile Photo",
            filetypes=[("Image files", "*.jpg *.jpeg *.png *.gif *.bmp")]
        )
        if file_path:
            self.photo_path = file_path
            self.photo_label.configure(text=os.path.basename(file_path))
    
    def populate_fields(self):
        """Populate form fields with existing student data"""
        data = self.student_data
        self.name_entry.insert(0, data.get('name', ''))
        self.student_id_entry.insert(0, data.get('student_id', ''))
        self.email_entry.insert(0, data.get('email', ''))
        self.phone_entry.insert(0, data.get('phone', ''))
        self.dob_entry.insert(0, data.get('dob', ''))
        self.gender_var.set(data.get('gender', 'Male'))
        self.class_entry.insert(0, data.get('class_section', ''))
        self.enrollment_entry.insert(0, data.get('enrollment_date', ''))
        self.grade_entry.insert(0, data.get('grade', ''))
        self.blood_var.set(data.get('blood_group', 'A+'))
        self.address_entry.insert("1.0", data.get('address', ''))
        self.parent_name_entry.insert(0, data.get('parent_name', ''))
        self.parent_contact_entry.insert(0, data.get('parent_contact', ''))
        self.emergency_entry.insert(0, data.get('emergency_contact', ''))
        
        if data.get('photo_path'):
            self.photo_path = data['photo_path']
            self.photo_label.configure(text=os.path.basename(self.photo_path))
    
    def save_student(self):
        # Collect form data
        student_data = {
            'name': self.name_entry.get().strip(),
            'student_id': self.student_id_entry.get().strip(),
            'email': self.email_entry.get().strip(),
            'phone': self.phone_entry.get().strip(),
            'dob': self.dob_entry.get().strip(),
            'gender': self.gender_var.get(),
            'class_section': self.class_entry.get().strip(),
            'enrollment_date': self.enrollment_entry.get().strip(),
            'grade': self.grade_entry.get().strip(),
            'blood_group': self.blood_var.get(),
            'address': self.address_entry.get("1.0", "end-1c").strip(),
            'parent_name': self.parent_name_entry.get().strip(),
            'parent_contact': self.parent_contact_entry.get().strip(),
            'emergency_contact': self.emergency_entry.get().strip(),
            'photo_path': self.photo_path or '',
            'attendance_record': self.student_data.get('attendance_record', []) if self.student_data else [],
            'fee_record': self.student_data.get('fee_record', []) if self.student_data else []
        }
        
        # Validate required fields
        required_fields = ['name', 'student_id', 'email', 'class_section']
        for field in required_fields:
            if not student_data[field]:
                messagebox.showerror("Error", f"Please fill in the {field.replace('_', ' ').title()} field")
                return
        
        try:
            if self.student_data:  # Edit mode
                success = self.db.update_student(self.student_data['student_id'], student_data)
                if success:
                    messagebox.showinfo("Success", "Student updated successfully!")
                    if self.callback:
                        self.callback()
                    self.window.destroy()
                else:
                    messagebox.showerror("Error", "Failed to update student")
            else:  # Add mode
                success, message = self.db.add_student(student_data)
                if success:
                    messagebox.showinfo("Success", "Student added successfully!")
                    if self.callback:
                        self.callback()
                    self.window.destroy()
                else:
                    messagebox.showerror("Error", message)
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {str(e)}")