"""
Purpose:
Automatically creates the initial project folder structure
and required empty files.

This script avoids manually creating folders and files.
Run using: python setup.py
"""
from pathlib import Path

# Existing project directory
PROJECT_PATH = Path(__file__).resolve().parent

# Folders to create
folders = [
    "database",
    "services",
    "scripts",
    "logs",
    "tests"
]

# Files to create
files = [
    "app.py",

    "database/__init__.py",
    "database/connection.py",
    "database/queries.py",

    "services/__init__.py",
    "services/data_validation.py",
    "services/data_cleaning.py",
    "services/purchase_service.py",

    "scripts/test_connection.py",
    "scripts/verify_tables.py",

    "tests/__init__.py",
    "tests/test_validation.py",

    "requirements.txt",
    "README.md",
    ".gitignore"
]

def create_folders():
    for folder in folders:
        path = PROJECT_PATH / folder
        path.mkdir(parents=True, exist_ok=True)
        print(f"[FOLDER] {folder}")

def create_files():
    for file in files:
        path = PROJECT_PATH / file
        path.parent.mkdir(parents=True, exist_ok=True)

        if not path.exists():
            path.touch()
            print(f"[CREATED] {file}")
        else:
            print(f"[EXISTS] {file}")

def main():
    print("Creating project structure...\n")

    create_folders()
    create_files()

    print("\nProject structure created successfully!")
    print(f"Project location: {PROJECT_PATH}")

if __name__ == "__main__":
    main()
