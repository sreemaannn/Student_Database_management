#!/usr/bin/env python3
"""
Student Data Information Management System
A complete student management application with MongoDB backend
"""

import sys
import os
from auth_window import AuthWindow
from main_window import MainWindow

def main():
    """Main application entry point"""
    try:
        # Show authentication window
        auth_window = AuthWindow()
        user = auth_window.run()
        
        # If user authenticated successfully, show main window
        if user:
            main_window = MainWindow(user)
            main_window.run()
        else:
            print("Authentication cancelled or failed")
    
    except Exception as e:
        print(f"Application error: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()