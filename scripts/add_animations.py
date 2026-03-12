import os
import glob

# Path to the website root
root_dir = r"d:\project\Antigravity\IIYC_website"

# Find all HTML files
html_files = glob.glob(os.path.join(root_dir, "**", "*.html"), recursive=True)

count = 0
for filepath in html_files:
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Check if we already have the scroll-progress div to avoid duplicates
    if '<div id="scroll-progress"></div>' not in content:
        # Insert the div right after the opening <body> tag
        new_content = content.replace('<body>', '<body>\n    <div id="scroll-progress"></div>')
        
        # Add float-anim to the hero image in index.html and hero-banner in general
        if 'index.html' in filepath:
             new_content = new_content.replace('class="img-fluid rounded-4 shadow-3"', 'class="img-fluid rounded-4 shadow-3 float-anim"')
             # also outreach collage etc
             new_content = new_content.replace('alt="Outreach" class="img-fluid"', 'alt="Outreach" class="img-fluid float-anim"')
             new_content = new_content.replace('alt="Preaching Zone" class="img-fluid"', 'alt="Preaching Zone" class="img-fluid float-anim"')
             new_content = new_content.replace('alt="Expertise Areas" class="img-fluid"', 'alt="Expertise Areas" class="img-fluid float-anim"')

        # Add float-anim to the AI bot image specifically
        if 'transforming-youth-spirituality.html' in filepath:
             new_content = new_content.replace('class="img-fluid rounded shadow-sm mb-2"', 'class="img-fluid rounded shadow-sm mb-2 float-anim"')
             
        if content != new_content:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(new_content)
            count += 1

print(f"Updated {count} HTML files.")
