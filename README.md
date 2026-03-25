# 🚀 Rename Files Instantly with Python

Rename hundreds of files in seconds using a simple Python script.
No manual work. No stress. Just automation ⚡

---

## 🎯 What This Does

* Renames all files inside a folder automatically
* Saves time and effort
* Perfect for organizing messy files

---

## ⚡ Example

**Before:**

```
img123.jpg
photo_final.png
random_file.jpeg
```

**After:**

```
image_0.jpg
image_1.jpg
image_2.jpg
```

---

## 🧠 How It Works

The script loops through all files in a folder and renames them using a clean numbering format.

---

## 💻 Usage

1. Open the script
2. Set your folder path:

```
folder = "C:/your/folder/path"
```

3. Run the script:

```
python rename.py
```

---

## 📂 Code

```python
import os

folder = "C:/your/folder/path"

files = os.listdir(folder)

for i, file in enumerate(files):
    new_name = f"image_{i}.jpg"
    
    old_path = os.path.join(folder, file)
    new_path = os.path.join(folder, new_name)
    
    os.rename(old_path, new_path)

print("Done!")
```

---

## ⚠️ Note

* Make sure the folder path is correct
* Backup important files before running

---

## 🌟 Why This Project?

This project shows how Python can automate boring tasks and save hours of manual work.

---

## 📢 Connect

Follow for more Python projects and tricks 🚀
