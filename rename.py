import os

folder = "C:/Users/acer/OneDrive/Desktop/files"

files = os.listdir(folder)

for i, file in enumerate(files):
    new_name = f"image_{i}.jpg"
    
    old_path = os.path.join(folder, file)
    new_path = os.path.join(folder, new_name)
    
    os.rename(old_path, new_path)

print("Done!")