import os

def organize_folder(folder_path):
    file_types = {
        "images": [".jpg", ".jpeg", ".png", ".gif"],
        "documents": [".pdf", ".docx", ".txt"],
        "scripts": [".py", ".js", ".html"]
    }

    files_moved = 0

    for filename in os.listdir(folder_path):
        file_path = os.path.join(folder_path, filename)

        if os.path.isfile(file_path):
            file_extension = os.path.splitext(filename)[1].lower()

            for category, extensions in file_types.items():
                if file_extension in extensions:
                    category_folder = os.path.join(folder_path, category)

                    if not os.path.exists(category_folder):
                        os.makedirs(category_folder)

                    new_path = os.path.join(category_folder, filename)
                    os.rename(file_path, new_path)
                    files_moved += 1
                    print(f"Moved {filename} to {category}/")

    print(f"\nDone. {files_moved} file(s) organized.")

print("=== File Organizer ===")
folder = input("Enter folder path to organize: ")
organize_folder(folder)