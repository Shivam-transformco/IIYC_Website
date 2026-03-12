import os

image_dir = r"D:\project\Antigravity\IIYC_website\assets\images"

mapping = {
    "946872_4a5b598f9f334166a89eb40fd734349a~mv2.png": "outreach-collage.png",
    "946872_51f0a833369e4fb09992a44ae8374490~mv2.png": "expertise-collage.png",
    "946872_e53cc3b272e24abc87f69441eed0e230~mv2.jpeg": "preaching-crowd.jpg"
}

for old_name, new_name in mapping.items():
    old_path = os.path.join(image_dir, old_name)
    new_path = os.path.join(image_dir, new_name)
    if os.path.exists(old_path):
        print(f"Renaming {old_name} to {new_name}...")
        os.rename(old_path, new_path)
    else:
        print(f"Skipping {old_name} (not found)")
