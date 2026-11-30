
import os
import shutil

print(" ___________________________________")
print("|                                   |")
print("|        JPG FILE AUTOMATION        |")
print("|                                   |")
print("|___________________________________|")

# Folder locations
old_folder = input("Enter folder name: ")
new_folder = input("Enter new folder name: ")

# Create new folder
if not os.path.exists(new_folder):
    os.mkdir(new_folder)

# Count moved files
total = 0

# Read files from the old folder
if os.path.exists(old_folder):

    files = os.listdir(old_folder)

    for name in files:

        if name.endswith(".jpg") or name.endswith(".JPG"):

            old_path = os.path.join(old_folder, name)
            new_path = os.path.join(new_folder, name)

            shutil.move(old_path, new_path)

            print(name, "successfully moved")
            total = total + 1

    print("\n---------- RESULT ----------")
    print("Total files moved:", total)
    print("All tasks completed!")

else:
    print("Folder not found!")

print("---------THE END---------")
