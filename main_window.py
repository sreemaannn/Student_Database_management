import customtkinter as ctk
from tkinter import messagebox, ttk
import tkinter as tk
from student_form import StudentForm
from database import Database
import pandas as pd
from tkinter import filedialog

class MainWindow:
    def __init__(self, user):
        self.user = user
        self.db = Database()
        
        self.window = ctk.CTk()
        self.window.title("Student Management System - Dashboard")
        self.window.geometry("1200x800")
        
        # Set theme
        ctk.set_appearance_mode("light")
        ctk.set_default_color_theme("blue")
        
        self.setup_ui()
        self.load_students()
    
    def setup_ui(self):
        # Header
        header_frame = ctk.CTkFrame(self.window)
        header_frame.pack(fill="x", padx=10, pady=(10, 0))
        
        title_label = ctk.CTkLabel(header_frame, text="Student Management System", 
                                 font=ctk.CTkFont(size=24, weight="bold"))
        title_label.pack(side="left", padx=20, pady=15)
        
        user_label = ctk.CTkLabel(header_frame, text=f"Welcome, {self.user['username']}", 
                                font=ctk.CTkFont(size=14))
        user_label.pack(side="right", padx=20, pady=15)
        
        # Control Panel
        control_frame = ctk.CTkFrame(self.window)
        control_frame.pack(fill="x", padx=10, pady=10)
        
        # Buttons
        btn_frame = ctk.CTkFrame(control_frame)
        btn_frame.pack(side="left", padx=20, pady=15)
        
        add_btn = ctk.CTkButton(btn_frame, text="Add Student", command=self.add_student)
        add_btn.pack(side="left", padx=(0, 10))
        
        edit_btn = ctk.CTkButton(btn_frame, text="Edit Student", command=self.edit_student)
        edit_btn.pack(side="left", padx=(0, 10))
        
        delete_btn = ctk.CTkButton(btn_frame, text="Delete Student", command=self.delete_student)
        delete_btn.pack(side="left", padx=(0, 10))
        
        export_btn = ctk.CTkButton(btn_frame, text="Export to Excel", command=self.export_to_excel)
        export_btn.pack(side="left", padx=(0, 10))
        
        # Search and Filter
        search_frame = ctk.CTkFrame(control_frame)
        search_frame.pack(side="right", padx=20, pady=15)
        
        ctk.CTkLabel(search_frame, text="Search:").pack(side="left", padx=(10, 5))
        
        self.search_entry = ctk.CTkEntry(search_frame, placeholder_text="Search students...")
        self.search_entry.pack(side="left", padx=(0, 10))
        self.search_entry.bind("<KeyRelease>", self.search_students)
        
        self.filter_var = ctk.StringVar(value="All Fields")
        filter_menu = ctk.CTkOptionMenu(search_frame, variable=self.filter_var, 
                                      values=["All Fields", "Name", "Student ID", "Class", "Email"])
        filter_menu.pack(side="left", padx=(0, 10))
        
        # Statistics Frame
        stats_frame = ctk.CTkFrame(self.window)
        stats_frame.pack(fill="x", padx=10, pady=(0, 10))
        
        self.total_students_label = ctk.CTkLabel(stats_frame, text="Total Students: 0", 
                                               font=ctk.CTkFont(size=14, weight="bold"))
        self.total_students_label.pack(side="left", padx=20, pady=10)
        
        # Student Table
        table_frame = ctk.CTkFrame(self.window)
        table_frame.pack(fill="both", expand=True, padx=10, pady=(0, 10))
        
        # Create Treeview with scrollbars
        tree_container = tk.Frame(table_frame)
        tree_container.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Treeview
        columns = ("ID", "Name", "Email", "Phone", "Class", "Grade", "Parent", "Enrollment")
        self.tree = ttk.Treeview(tree_container, columns=columns, show="headings", height=15)
        
        # Define column headings and widths
        column_widths = {"ID": 100, "Name": 150, "Email": 180, "Phone": 120, 
                        "Class": 80, "Grade": 80, "Parent": 150, "Enrollment": 100}
        
        for col in columns:
            self.tree.heading(col, text=col, command=lambda c=col: self.sort_column(c))
            self.tree.column(col, width=column_widths.get(col, 100), minwidth=50)
        
        # Scrollbars
        v_scrollbar = ttk.Scrollbar(tree_container, orient="vertical", command=self.tree.yview)
        h_scrollbar = ttk.Scrollbar(tree_container, orient="horizontal", command=self.tree.xview)
        
        self.tree.configure(yscrollcommand=v_scrollbar.set, xscrollcommand=h_scrollbar.set)
        
        # Pack scrollbars and treeview
        self.tree.grid(row=0, column=0, sticky="nsew")
        v_scrollbar.grid(row=0, column=1, sticky="ns")
        h_scrollbar.grid(row=1, column=0, sticky="ew")
        
        tree_container.grid_rowconfigure(0, weight=1)
        tree_container.grid_columnconfigure(0, weight=1)
        
        # Bind double-click to edit
        self.tree.bind("<Double-1>", lambda e: self.edit_student())
        
        self.sort_reverse = False
    
    def load_students(self):
        """Load all students into the table"""
        # Clear existing items
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        students = self.db.get_all_students()
        
        for student in students:
            self.tree.insert("", "end", values=(
                student.get('student_id', ''),
                student.get('name', ''),
                student.get('email', ''),
                student.get('phone', ''),
                student.get('class_section', ''),
                student.get('grade', ''),
                student.get('parent_name', ''),
                student.get('enrollment_date', '')
            ))
        
        # Update statistics
        self.total_students_label.configure(text=f"Total Students: {len(students)}")
    
    def add_student(self):
        """Open add student form"""
        StudentForm(self.window, self.db, callback=self.load_students)
    
    def edit_student(self):
        """Open edit student form for selected student"""
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a student to edit")
            return
        
        item = self.tree.item(selected[0])
        student_id = item['values'][0]
        
        student_data = self.db.get_student_by_id(student_id)
        if student_data:
            StudentForm(self.window, self.db, callback=self.load_students, student_data=student_data)
        else:
            messagebox.showerror("Error", "Student not found")
    
    def delete_student(self):
        """Delete selected student"""
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a student to delete")
            return
        
        item = self.tree.item(selected[0])
        student_id = item['values'][0]
        student_name = item['values'][1]
        
        if messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete {student_name}?"):
            if self.db.delete_student(student_id):
                messagebox.showinfo("Success", "Student deleted successfully")
                self.load_students()
            else:
                messagebox.showerror("Error", "Failed to delete student")
    
    def search_students(self, event=None):
        """Search students based on query and filter"""
        query = self.search_entry.get().strip()
        
        if not query:
            self.load_students()
            return
        
        filter_field = self.filter_var.get().lower().replace(" ", "_")
        if filter_field == "all_fields":
            filter_field = "all"
        elif filter_field == "student_id":
            filter_field = "student_id"
        elif filter_field == "class":
            filter_field = "class_section"
        
        students = self.db.search_students(query, filter_field)
        
        # Clear existing items
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Add filtered results
        for student in students:
            self.tree.insert("", "end", values=(
                student.get('student_id', ''),
                student.get('name', ''),
                student.get('email', ''),
                student.get('phone', ''),
                student.get('class_section', ''),
                student.get('grade', ''),
                student.get('parent_name', ''),
                student.get('enrollment_date', '')
            ))
        
        # Update statistics
        self.total_students_label.configure(text=f"Total Students: {len(students)} (filtered)")
    
    def sort_column(self, col):
        """Sort table by column"""
        data = []
        for child in self.tree.get_children(''):
            data.append((self.tree.set(child, col), child))
        
        # Sort data
        data.sort(reverse=self.sort_reverse)
        
        # Rearrange items in sorted positions
        for index, (val, child) in enumerate(data):
            self.tree.move(child, '', index)
        
        # Toggle sort direction
        self.sort_reverse = not self.sort_reverse
    
    def export_to_excel(self):
        """Export student data to Excel file"""
        try:
            students = self.db.get_all_students()
            if not students:
                messagebox.showwarning("Warning", "No students to export")
                return
            
            # Convert to DataFrame
            df = pd.DataFrame(students)
            
            # Select file location
            file_path = filedialog.asksaveasfilename(
                defaultextension=".xlsx",
                filetypes=[("Excel files", "*.xlsx"), ("All files", "*.*")],
                title="Save Excel File"
            )
            
            if file_path:
                df.to_excel(file_path, index=False)
                messagebox.showinfo("Success", f"Data exported successfully to {file_path}")
        
        except Exception as e:
            messagebox.showerror("Error", f"Failed to export data: {str(e)}")
    
    def run(self):
        self.window.mainloop()