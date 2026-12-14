import os

def read_file(file_path):
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            return file.read()
    except Exception as e:
        print(f"An error occurred while reading file: {file_path}")
        print(e)

def write_to_file(file_path, content):
    try:
        with open(file_path, 'w', encoding='utf-8') as file:
            file.write(content)
        print(f"Content has been written to {file_path}")
    except Exception as e:
        print(f"An error occurred while writing to file: {file_path}")
        print(e)

def create_directory(dir_path):
       try:
           os.makedirs(dir_path, exist_ok=True)
           print(f"Directory {dir_path} has been created")
       except Exception as e:
           print(f"An error occurred while creating directory: {dir_path}")
           print(e)

def delete_directory(dir_path):
    try:
        if os.path.exists(dir_path):
            os.rmdir(dir_path)
            print(f"Directory {dir_path} has been deleted")
    except Exception as e:
        print(f"An error occurred while deleting directory: {dir_path}")
        print(e)

def walk_through_directory(dir_path):
    for root, dirs, files in os.walk(dir_path):
        print(f"Path: {root}")
        print("Directories:", dirs)
        print("Files:", files)