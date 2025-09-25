import os
import shutil
import re
import requests

#Define source and destination folders (adjust paths as needed)
source_folder="source_images"
destination_folder="moved_images"

#Create source and destination folders if they don't exist
os.makedirs(source_folder,exist_ok=True)
os.makedirs(destination_folder,exist_ok=True)

#Regex pattern to match .jpg files (case-insensitive)
jpg_pattern=re.compile(r'.+\.jpg$',re.IGNORECASE)

#URL of a sample image to download (demonstrates requests and file handling)
sample_image_url="https://via.placeholder.com/150.jpg"
sample_image_filename="sample_downloaded.jpg"
sample_image_path=os.path.join(source_folder,sample_image_filename)

def download_sample_image():
    """Download a sample image to the source folder."""
    if not os.path.exists(sample_image_path):
        print(f"Downloading sample image to {sample_image_path} ...")
        try:
            response=requests.get(sample_image_url)
            response.raise_for_status()  #Raise error for bad status
            with open(sample_image_path, 'wb') as f:
                f.write(response.content)
            print("Sample image downloaded successfully.")
        except requests.RequestException as e:
            print("Failed to download sample image: {e}")
    else:
        print("Sample image already exists, skipping download.")

def move_jpg_files():
    """Move all .jpg files from source_folder to destination_folder."""
    moved_files=[]
    for filename in os.listdir(source_folder):
        if jpg_pattern.match(filename):
            src_path=os.path.join(source_folder,filename)
            dest_path=os.path.join(destination_folder,filename)
            try:
                shutil.move(src_path, dest_path)
                moved_files.append(filename)
            except Exception as e:
                print(f"Error moving file {filename}: {e}")
    return moved_files

def main():
    download_sample_image()
    moved_files=move_jpg_files()
    if moved_files:
        print("\nMoved the following .jpg files:")
        for f in moved_files:
            print(f" - {f}")
    else:
        print("\nNo .jpg files found to move.")

if __name__ == "__main__":
    main()