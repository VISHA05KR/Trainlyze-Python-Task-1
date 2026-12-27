import os
import shutil
import sys

FILE_CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".ppt", ".pptx", ".xls", ".xlsx"],
    "Audios": [".mp3", ".wav", ".aac", ".flac"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov"],
    "Installers": [".exe", ".msi", ".apk", ".deb"]
}
def get_category(extension):
    """Identify the category based on file extension."""

    for category, extensions in FILE_CATEGORIES.items():
        if extension.lower() in extensions:
            return category
    return None
def get_unique_filename(destination):
    """Prevent overwriting files with duplicate names."""

    if not os.path.exists(destination):
        return destination
    folder = os.path.dirname(destination)
    filename = os.path.basename(destination)
    name, extension = os.path.splitext(filename)
    counter = 1
    while True:
        new_filename = f"{name}_{counter}{extension}"
        new_destination = os.path.join(folder, new_filename)

        if not os.path.exists(new_destination):
            return new_destination
        counter += 1
def organize_files(directory):
    if not os.path.isdir(directory):
        print("Error: Invalid directory path!")
        return
    scanned = 0
    moved = 0
    skipped = 0
    print("\n========== FILE ORGANIZER ==========")
    for filename in os.listdir(directory):
        source = os.path.join(directory, filename)
        if not os.path.isfile(source):
            continue
        scanned += 1
        extension = os.path.splitext(filename)[1].lower()
        category = get_category(extension)
        if category is None:
            print(f"Skipped: {filename} (Unknown file type)")
            skipped += 1
            continue
        category_folder = os.path.join(directory, category)

        os.makedirs(category_folder, exist_ok=True)

        destination = os.path.join(category_folder, filename)
        destination = get_unique_filename(destination)

        try:
            shutil.move(source, destination)

            print(f"Moved: {filename} -> {category}/")
            moved += 1

        except OSError as error:
            print(f"Error moving {filename}: {error}")

    print("\n========== ORGANIZATION SUMMARY ==========")
    print(f"Total files scanned : {scanned}")
    print(f"Files moved         : {moved}")
    print(f"Files skipped       : {skipped}")
    print("==========================================")
if __name__ == "__main__":

    if len(sys.argv) > 1:
        folder_path = sys.argv[1]
    else:
        folder_path = input("Enter the directory path to organize: ").strip()
    organize_files(folder_path)