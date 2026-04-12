import os
import re

base_dir = "/Users/rochellehembra/Downloads/2PORTFOLIO/SEO Portfolio 2026/"
assets_dir = os.path.join(base_dir, "assets")

# Get list of files in assets
assets_files = set()
for f in os.listdir(assets_dir):
    if os.path.isfile(os.path.join(assets_dir, f)):
        assets_files.add(f)

# Get list of HTML files
html_files = [f for f in os.listdir(base_dir) if f.endswith('.html')]

for html_file in html_files:
    file_path = os.path.join(base_dir, html_file)
    with open(file_path, 'r') as f:
        content = f.read()
    
    # Find all src="assets/..."
    matches = re.findall(r'src=["\']assets/([^"\']+)["\']', content)
    for img_name in matches:
        if img_name not in assets_files:
            print(f"MISSING: {img_name} in {html_file}")
        else:
            # Check case sensitivity
            # os.listdir is already the real name
            pass

    # Find matches without assets/ prefix
    matches_no_prefix = re.findall(r'src=["\'](?!assets/|http|#)([^"\']+\.(?:png|jpg|jpeg|gif|svg|webp|mp4|mov))["\']', content)
    for img_name in matches_no_prefix:
        if img_name in assets_files:
            print(f"WRONG PATH: {img_name} in {html_file} (should be assets/{img_name})")
        elif not os.path.exists(os.path.join(base_dir, img_name)):
            print(f"MISSING (No Prefix): {img_name} in {html_file}")
