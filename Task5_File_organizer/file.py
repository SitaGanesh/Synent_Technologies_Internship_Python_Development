
import os
import shutil

# Get the directory path from the user
folder_path = input("Enter the folder path to organize: ")

# Define file categories and their extensions
file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".svg"],
    "Docs": [".pdf", ".doc", ".docx", ".txt", ".xlsx", ".pptx"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov"],
    "Audio": [".mp3", ".wav", ".aac"],
    "Others": []
}

# Check whether the folder exists
if not os.path.isdir(folder_path):
    print("Invalid folder path!")

else:
    # Read all files in the directory
    files = os.listdir(folder_path)

    for file in files:

        file_path = os.path.join(folder_path, file)

        # Skip folders
        if os.path.isfile(file_path):

            # Get the file extension
            extension = os.path.splitext(file)[1].lower()

            # Find the appropriate category
            category = "Others"

            for folder, extensions in file_types.items():
                if extension in extensions:
                    category = folder
                    break

            # Create destination folder if it doesn't exist
            destination_folder = os.path.join(folder_path, category)

            os.makedirs(destination_folder, exist_ok=True)

            # Move file into the destination folder
            destination_path = os.path.join(destination_folder, file)

            shutil.move(file_path, destination_path)

            print(f"Moved: {file} -> {category}")

    print("\nFile organization completed!")
