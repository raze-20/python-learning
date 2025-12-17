import shutil
from os import listdir, makedirs
from os.path import isfile, join, exists, splitext

documents = (".txt", ".pdf", ".docx", ".xlsx", ".pptx", ".odt", ".csv")
programs = (".exe", ".deb", ".AppImage", ".msi")
script_files = (".py", ".sh", ".bat", ".ps1")
vm_files = (".iso", ".ova", ".vmdk", ".bundle")
pictures = (".jpg", ".jpeg", ".png", ".gif", ".bmp")

dirs = ("documents", "programs", "script_files", "vm_dir", "pictures")
# downloads_dir = "D:\\home\\downloads" # For Windows
# downloads_dir = "/home/user/downloads" # For Linux
files = [file for file in listdir(downloads_dir) if isfile(join(downloads_dir, file))]
for file in files:
    source_path = join(downloads_dir, file)
    
    name, ext = splitext(file)

    if ext in documents:
        destination_path = join(downloads_dir, dirs[0])
        if exists(destination_path):
            shutil.move(source_path, destination_path)
        else:
            makedirs(destination_path)
            shutil.move(source_path, destination_path)
    elif ext in programs:
        destination_path = join(downloads_dir, dirs[1])
        if exists(destination_path):
            shutil.move(source_path, destination_path)
        else:
            makedirs(destination_path)
            shutil.move(source_path, destination_path)
    elif ext in script_files:
        destination_path = join(downloads_dir, dirs[2])
        if exists(destination_path):
            shutil.move(source_path, destination_path)
        else:
            makedirs(destination_path)
            shutil.move(source_path, destination_path)
    elif ext in vm_files:
        destination_path = join(downloads_dir, dirs[2])
        if exists(destination_path):
            shutil.move(source_path, destination_path)
        else:
            makedirs(destination_path)
            shutil.move(source_path, destination_path)
    elif ext in pictures:
        destination_path = join(downloads_dir, dirs[3])
        if exists(destination_path):
            shutil.move(source_path, destination_path)
        else:
            makedirs(destination_path)
            shutil.move(source_path, destination_path)
    else:
        print(f"No have dir to {file}")
