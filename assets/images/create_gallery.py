import os

image_dir = r"D:\project\Antigravity\IIYC_website\assets\images"
images = os.listdir(image_dir)

html = "<html><body><h1>Asset Gallery</h1><div style='display:flex; flex-wrap:wrap;'>"
for img in images:
    html += f"<div style='margin:10px; border:1px solid #ccc; padding:10px;'>"
    html += f"<h3>{img}</h3>"
    html += f"<img src='{img}' style='max-width:300px; height:auto;' /><br/>"
    html += f"</div>"
html += "</div></body></html>"

with open(os.path.join(image_dir, "gallery.html"), "w", encoding='utf-8') as f:
    f.write(html)
print(f"Gallery created at {os.path.join(image_dir, 'gallery.html')}")
