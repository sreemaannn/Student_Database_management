import pymongo
from pymongo import MongoClient
import bcrypt
from datetime import datetime

class Database:
    def __init__(self):
        self.client = MongoClient('mongodb://localhost:27017/')
        self.db = self.client['student_management']
        self.users = self.db['users']
        self.students = self.db['students']
    
    def create_user(self, username, password, email):
        """Create new user with hashed password"""
        if self.users.find_one({"username": username}):
            return False, "Username already exists"
        
        hashed_password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
        user_data = {
            "username": username,
            "password": hashed_password,
            "email": email,
            "created_at": datetime.now()
        }
        self.users.insert_one(user_data)
        return True, "User created successfully"
    
    def authenticate_user(self, username, password):
        """Authenticate user login"""
        user = self.users.find_one({"username": username})
        if user and bcrypt.checkpw(password.encode('utf-8'), user['password']):
            return True, user
        return False, None
    
    def add_student(self, student_data):
        """Add new student to database"""
        if self.students.find_one({"student_id": student_data["student_id"]}):
            return False, "Student ID already exists"
        
        student_data["created_at"] = datetime.now()
        result = self.students.insert_one(student_data)
        return True, str(result.inserted_id)
    
    def get_all_students(self):
        """Get all students from database"""
        return list(self.students.find({}, {"_id": 0}))
    
    def update_student(self, student_id, updated_data):
        """Update student information"""
        result = self.students.update_one(
            {"student_id": student_id},
            {"$set": updated_data}
        )
        return result.modified_count > 0
    
    def delete_student(self, student_id):
        """Delete student from database"""
        result = self.students.delete_one({"student_id": student_id})
        return result.deleted_count > 0
    
    def search_students(self, query, field="name"):
        """Search students by field"""
        if field == "all":
            filter_query = {
                "$or": [
                    {"name": {"$regex": query, "$options": "i"}},
                    {"student_id": {"$regex": query, "$options": "i"}},
                    {"email": {"$regex": query, "$options": "i"}},
                    {"class_section": {"$regex": query, "$options": "i"}}
                ]
            }
        else:
            filter_query = {field: {"$regex": query, "$options": "i"}}
        
        return list(self.students.find(filter_query, {"_id": 0}))
    
    def get_student_by_id(self, student_id):
        """Get specific student by ID"""
        return self.students.find_one({"student_id": student_id}, {"_id": 0})