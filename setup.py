from setuptools import setup, find_packages

setup(
    name="student-management-system",
    version="1.0.0",
    description="A comprehensive student data management system with MongoDB backend",
    author="Student Management System",
    packages=find_packages(),
    install_requires=[
        "pymongo>=4.6.0",
        "customtkinter>=5.2.0",
        "Pillow>=10.1.0",
        "bcrypt>=4.1.2",
        "pandas>=2.1.4",
        "openpyxl>=3.1.2"
    ],
    python_requires=">=3.7",
    entry_points={
        "console_scripts": [
            "student-management=main:main",
        ],
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Education",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
)