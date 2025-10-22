import os
import shutil

def organize_files(folder):
    extensions = {
        'Images': ['.jpg', '.jpeg', '.png', '.gif'],
        'Documents': ['.pdf', '.docx', '.txt', '.pptx'],
        'Videos': ['.mp4', '.mkv', '.avi'],
        'Music': ['.mp3', '.wav']
    }

    for filename in os.listdir(folder):
        filepath = os.path.join(folder, filename)
        if os.path.isfile(filepath):
            _, ext = os.path.splitext(filename)
            for category, exts in extensions.items():
                if ext.lower() in exts:
                    target_folder = os.path.join(folder, category)
                    os.makedirs(target_folder, exist_ok=True)
                    shutil.move(filepath, os.path.join(target_folder, filename))
                    print(f"Moved: {filename} → {category}")
                    break

if __name__ == "__main__":
    path = input("Enter folder path to organize: ")
    if os.path.exists(path):
        organize_files(path)
        print("\n Files organized successfully!")
    else:
        print("️ Invalid folder path!")
