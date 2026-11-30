# 🖼️ JPG File Automation

---

## 📌 About The Project

**JPG File Automation** is a Python-based file management tool designed to automatically identify and move JPG image files from a source folder to a destination folder.

Instead of manually searching and transferring images, this program automates the entire process using Python's built-in `os` and `shutil` modules.

It saves time, reduces manual effort, and makes file organization easier.

## ✨ Features

- 📂 **Automatic Folder Creation** – Creates the destination folder if it does not exist.
- 🖼️ **JPG File Detection** – Identifies `.jpg` and `.JPG` files.
- 🚀 **Automatic File Moving** – Moves matching images to the destination folder.
- 🔢 **File Counter** – Displays the total number of successfully moved files.
- ⚠️ **Error Handling** – Checks whether the source folder exists.
- 💻 **User Friendly** – Simple command-line interface.
- 📊 **Completion Report** – Displays the final result after execution.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python 3 | Main programming language |
| os module | Folder and file management |
| shutil module | Moving files between folders |

## 📁 Project Structure

```text
JPG-File-Automation/
│
├── jpg_automation.py
│
└── README.md
```

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/JPG-File-Automation.git
```

### 2. Navigate to the Project Folder

```bash
cd JPG-File-Automation
```

### 3. Run the Python Program

```bash
python jpg_automation.py
```

**Requirements:** Python 3.x installed on your system.

No external libraries are required.

## ▶️ How to Use

1. Run the Python script.
2. Enter the name or path of the source folder.
3. Enter the name or path of the destination folder.
4. The program automatically searches for JPG images.
5. Matching files are moved to the destination folder.
6. A completion report displays the total number of files moved.

## 💡 Sample Output

```text
 ___________________________________
|                                   |
|        JPG FILE AUTOMATION        |
|                                   |
|___________________________________|

Enter folder name: images
Enter new folder name: jpg_files

photo1.jpg successfully moved
photo2.jpg successfully moved
photo3.JPG successfully moved

---------- RESULT ----------
Total files moved: 3
All tasks completed!
---------THE END---------
```

## 🔄 How It Works

```text
       START
         |
         v
  Enter Source Folder
         |
         v
 Enter Destination Folder
         |
         v
  Create Destination Folder
         |
         v
   Check Source Folder
         |
         v
  Read All Available Files
         |
         v
   Find JPG / jpg Files
         |
         v
    Move Matching Files
         |
         v
    Count Moved Files
         |
         v
   Display Final Result
         |
         v
        END
```

## 🎯 Project Objective

The main objective of this project is to demonstrate how Python can be used for basic file automation and directory management.

It helps beginners understand:

- File handling in Python.
- Directory management using the `os` module.
- File movement using the `shutil` module.
- Conditional statements and loops.
- User input and basic error handling.

## 🚀 Future Improvements

Some features that can be added in future versions:

- Support for PNG, JPEG, and other image formats.
- Automatic image sorting by date.
- Duplicate file detection.
- Graphical User Interface (GUI).
- File organization by image extensions.
- Detailed activity logs.

## 👨‍💻 Author

**Saptarshi Maji**

B.Tech – Computer Science & Engineering  
Asansol Engineering College

## 📜 License

This project is open-source and available under the **MIT License**.

---