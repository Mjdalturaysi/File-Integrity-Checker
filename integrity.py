import hashlib
import os
import json


def calculate_hash(file_path):
    with open(file_path, "rb") as file:
        hash_object = hashlib.sha256()

        data = file.read()
        hash_object.update(data)

    return hash_object.hexdigest()


def scan_folder(folder_path):
    files_hashes = {}

    for file_name in os.listdir(folder_path):
        file_path = os.path.join(folder_path, file_name)
        files_hashes[file_name] = calculate_hash(file_path)

    return files_hashes


def save_database(data):
    with open("database.json", "w") as file:
        json.dump(data, file, indent=4)


def load_database():
    with open("database.json", "r") as file:
        return json.load(file)


def compare_files(old_data, new_data):

    modified = 0
    deleted = 0
    new = 0
    unchanged = 0

    print("=" * 40)
    print("      File Integrity Report")
    print("=" * 40)

    # مقارنة الملفات القديمة
    for file_name in old_data:

        if file_name in new_data:

            if old_data[file_name] == new_data[file_name]:
                print(f"[OK] {file_name} - Unchanged")
                unchanged += 1

            else:
                print(f"[WARNING] {file_name} - Modified")
                modified += 1

        else:
            print(f"[DELETED] {file_name}")
            deleted += 1

    # البحث عن الملفات الجديدة
    for file_name in new_data:

        if file_name not in old_data:
            print(f"[NEW] {file_name}")
            new += 1

    print("=" * 40)
    print("Summary")
    print("=" * 40)

    print(f"Unchanged : {unchanged}")
    print(f"Modified  : {modified}")
    print(f"Deleted   : {deleted}")
    print(f"New Files : {new}")

    print("=" * 40)
    print("Scan Completed")
    print("=" * 40)