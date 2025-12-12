import os
import shutil

documents = (".txt", ".pdf")
programs = (".exe", ".deb", ".AppImage")
vm_files = (".iso", ".ova", ".vmdk")
pictures = (".jpg", ".jpeg")

# downloads = "home/armando/Downloads"
downloads_dir = "/home/armando/Python/Python-Learning"
documents_dir = "/home/armando/Python/Python-Learning/documents"
programs_dir = "/home/armando/Python/Python-Learning/programs"
vm_dir = "/home/armando/Downloads/vm_dir"
pictures_dir = "/home/armando/Downloads/pictures"
file = "text.txt"

source_path = os.path.join(downloads_dir, file)
destination_path = os.path.join(documents_dir, file)

name, ext = os.path.splitext(file)

if ext in documents:
    shutil.move(source_path, documents_dir)
elif ext in programs:
    # move it to the programs directory
    # shutil.move()
    print()
elif ext in vm_files:
    # move it to the vm_files directory
    print()
elif ext in pictures:
    print()
else:
    print()
