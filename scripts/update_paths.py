import os

root_dir = r"D:\project\Antigravity\IIYC_website"
articles_dir = os.path.join(root_dir, "articles")

root_files = [
    "index.html", "blog.html", "programs.html", "team.html", 
    "outreach.html", "preaching-zone.html", "expertise-areas.html"
]

# Replacement rules for root level files
root_replacements = {
    'href="style.css"': 'href="assets/css/style.css"',
    'src="script.js"': 'src="assets/js/script.js"',
    'href="home.html"': 'href="index.html"'
}

# Replacement rules for article level files
article_replacements = {
    'href="../style.css"': 'href="../assets/css/style.css"',
    'src="../script.js"': 'src="../assets/js/script.js"',
    'href="../home.html"': 'href="../index.html"'
}

def update_files(directory, files, replacements):
    for filename in files:
        filepath = os.path.join(directory, filename)
        if not os.path.exists(filepath):
            print(f"File not found: {filepath}")
            continue
        
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        for old, new in replacements.items():
            content = content.replace(old, new)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Updated: {filename}")

# Update root files
update_files(root_dir, root_files, root_replacements)

# Update article files
article_files = [f for f in os.listdir(articles_dir) if f.endswith(".html")]
update_files(articles_dir, article_files, article_replacements)
