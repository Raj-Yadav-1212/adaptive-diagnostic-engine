import os

# Define all folders
folders = [
    "app/models",
    "app/routes", 
    "app/services",
    "app/database",
    "data"
]

# Define all files
files = [
    "app/__init__.py",
    "app/main.py",
    "app/models/__init__.py",
    "app/routes/__init__.py",
    "app/services/__init__.py",
    "app/services/llm_service.py",
    "app/database/__init__.py",
    "data/seed_questions.py",
    ".env"
]

# Create folders
for folder in folders:
    os.makedirs(folder, exist_ok=True)
    print(f"Created folder: {folder}")

# Create files
for file in files:
    with open(file, "w") as f:
        pass
    print(f"Created file: {file}")

print("\n✅ Project structure created successfully!")
