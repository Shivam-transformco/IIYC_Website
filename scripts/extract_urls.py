import re

html_path = r'D:\project\Antigravity\IIYC_website\iiycofficial5.wixsite.com\mysite.html'
try:
    with open(html_path, 'r', encoding='utf-8') as f:
        content = f.read()
except Exception as e:
    print(f"Error reading file: {e}")
    exit(1)

# Find anything that looks like a wixstatic media URL or a media URL from the domain
# Wix URLs often are like static.wixstatic.com/media/ID~v1/v/file.jpg
# Or simply ID.jpg
urls = re.findall(r'https?://(?:static\.wixstatic\.com/media/|iiycofficial5\.wixsite\.com/media/)[a-zA-Z0-9_\.~%#-]+', content)

# Also handle escaped versions: https:\/\/static.wixstatic.com\/media\/
urls += [url.replace('\\/', '/') for url in re.findall(r'https?:\\/\\/(?:static\.wixstatic\.com\\/media\\/|iiycofficial5\.wixsite\.com\\/media\\/)[a-zA-Z0-9_\.~%#-]+', content)]

# Remove duplicates
unique_urls = sorted(list(set(urls)))

for url in unique_urls:
    print(url)
