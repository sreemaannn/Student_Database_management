# Student Data Information Management System

A comprehensive student management system built with Python, CustomTkinter, and MongoDB.

## Features

### Authentication
- Secure login and signup system
- Password hashing with bcrypt
- User session management

### Student Management
- Add new students with comprehensive information
- Edit existing student records
- Delete student records with confirmation
- View all students in a sortable table

### Student Data Fields
- Personal Information: Name, Student ID, Email, Phone, DOB, Gender
- Academic Information: Class/Section, Grade, Enrollment Date, Blood Group
- Contact Information: Address, Parent/Guardian details, Emergency contact
- Profile Photo upload and display

### Advanced Features
- Search and filter students by multiple criteria
- Sort table columns (ascending/descending)
- Export student data to Excel
- Real-time search with multiple filter options
- Professional UI with CustomTkinter

## Installation

1. **Install MongoDB**
   - Download and install MongoDB Community Server
   - Start MongoDB service (default port: 27017)

2. **Install Python Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Application**
   ```bash
   python main.py
   ```

## Project Structure

```
student_management_system/
├── main.py              # Application entry point
├── auth_window.py       # Authentication window
├── main_window.py       # Main dashboard
├── student_form.py      # Add/Edit student form
├── database.py          # MongoDB operations
├── requirements.txt     # Python dependencies
└── README.md           # This file
```

## Database Schema

### Users Collection
```json
{
  "username": "string",
  "password": "hashed_string",
  "email": "string",
  "created_at": "datetime"
}
```

### Students Collection
```json
{
  "student_id": "string",
  "name": "string",
  "email": "string",
  "phone": "string",
  "dob": "string",
  "gender": "string",
  "class_section": "string",
  "enrollment_date": "string",
  "address": "string",
  "parent_name": "string",
  "parent_contact": "string",
  "emergency_contact": "string",
  "blood_group": "string",
  "grade": "string",
  "photo_path": "string",
  "attendance_record": [],
  "fee_record": [],
  "created_at": "datetime"
}
```

## Usage

1. **First Time Setup**
   - Run the application
   - Click "Sign Up" to create an admin account
   - Login with your credentials

2. **Adding Students**
   - Click "Add Student" button
   - Fill in all required fields
   - Optionally upload a profile photo
   - Click "Save Student"

3. **Managing Students**
   - Use the search bar to find specific students
   - Double-click any row to edit student details
   - Select a student and click "Delete" to remove
   - Use column headers to sort the table

4. **Exporting Data**
   - Click "Export to Excel" to save student data
   - Choose location and filename for the Excel file

## Requirements

- Python 3.7+
- MongoDB 4.0+
- Required Python packages (see requirements.txt)

## Security Features

- Password hashing with bcrypt
- Input validation and sanitization
- Secure database connections
- User authentication required for all operations

## Future Enhancements

- Attendance tracking with calendar view
- Fee management with payment history
- Report generation and analytics
- Email notifications
- Backup and restore functionality
- Multi-user roles and permissions

## Troubleshooting

1. **MongoDB Connection Error**
   - Ensure MongoDB service is running
   - Check connection string in database.py
   - Verify MongoDB is accessible on localhost:27017

2. **Import Errors**
   - Install all required packages: `pip install -r requirements.txt`
   - Ensure Python version compatibility

3. **GUI Issues**
   - Update CustomTkinter: `pip install --upgrade customtkinter`
   - Check display scaling settings on Windows

## License

This project is open source and available under the MIT License.