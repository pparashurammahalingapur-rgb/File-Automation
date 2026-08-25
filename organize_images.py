import os
import shutil

source_folder = "images"
destination_folder = os.path.join(source_folder, "jpg_files")

# Create destination folder
os.makedirs(destination_folder, exist_ok=True)

# Check all files
for filename in os.listdir(source_folder):

    source_path = os.path.join(source_folder, filename)

    if os.path.isfile(source_path) and filename.lower().endswith(".jpg"):

        destination_path = os.path.join(destination_folder, filename)

        shutil.move(source_path, destination_path)

        print(f"Moved: {filename}")

print("JPG file organization completed successfully!")