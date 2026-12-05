
import os
import shutil

# Step 1: Define file categories and extensions
file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".pptx", ".xlsx"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov"],
    "Music": [".mp3", ".wav", ".aac"],
    "Others": []
}

# Step 2: Get the folder path from the user
folder_path = input("Enter the folder path to organize: ")
folder_path = folder_path.strip().strip('"')

# Step 3: Check whether the folder exists
if not os.path.isdir(folder_path):
    print("Error: Folder does not exist!")

else:
    print("\nOrganizing files...\n")

    # Step 4: Read all files in the selected folder
    for file in os.listdir(folder_path):

        file_path = os.path.join(folder_path, file)

        # Skip folders and process only files
        if not os.path.isfile(file_path):
            continue

        # Step 5: Get the file extension
        extension = os.path.splitext(file)[1].lower()

        # Step 6: Identify the file category
        category = "Others"

        for folder, extensions in file_types.items():
            if extension in extensions:
                category = folder
                break

        # Step 7: Create the destination folder
        destination_folder = os.path.join(folder_path, category)
        os.makedirs(destination_folder, exist_ok=True)

        # Step 8: Set the destination file path
        destination = os.path.join(destination_folder, file)

        # Step 9: Avoid overwriting duplicate filenames
        name, ext = os.path.splitext(file)
        count = 1

        while os.path.exists(destination):
            new_name = f"{name}_{count}{ext}"
            destination = os.path.join(destination_folder, new_name)
            count += 1

        # Step 10: Move the file
        try:
            shutil.move(file_path, destination)
            print(f"Moved: {file} -> {category}")

        except OSError as error:
            print(f"Could not move {file}: {error}")

    # Step 11: Display completion message
    print("\nFile organization completed successfully!")
