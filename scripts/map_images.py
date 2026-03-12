import re
import os

html_path = r'D:\project\Antigravity\IIYC_website\iiycofficial5.wixsite.com\mysite.html'
image_dir = r"D:\project\Antigravity\IIYC_website\assets\images"
images = os.listdir(image_dir)

with open(html_path, 'r', encoding='utf-8') as f:
    content = f.read()

mapping = {}
for img in images:
    # Wix often uses the filename or a part of it in data-image-info or src
    # We'll look for the first 20 characters of the filename which is usually the unique hash
    img_id = img.split('~')[0] if '~' in img else img
    
    # Find the nearest comp-id or text
    # This is a bit complex, but we can look for the ID in the content
    pos = content.find(img)
    if pos == -1:
        pos = content.find(img_id)
        
    if pos != -1:
        # Search backwards for "comp-"
        start = max(0, pos - 1000)
        chunk = content[start:pos]
        comp_ids = re.findall(r'id="(comp-[a-zA-Z0-9]+)"', chunk)
        if comp_ids:
            mapping[img] = comp_ids[-1]
        else:
            mapping[img] = "Unknown Section"
    else:
        mapping[img] = "Not found in HTML"

for img, section in mapping.items():
    print(f"{img} -> {section}")
