import glob
import os

target_dir = '/Users/rochellehembra/Documents/2PORTFOLIO/SEO Portfolio 2026'
script_tag = '    <script src="assets/scroll-animations.js"></script>\n'

html_files = glob.glob(os.path.join(target_dir, '*.html'))
count = 0

for file_path in html_files:
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    if 'scroll-animations.js' not in content:
        # Find closing body tag and insert script just before it
        if '</body>' in content:
            new_content = content.replace('</body>', script_tag + '</body>')
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(new_content)
            count += 1
            print(f"Updated {os.path.basename(file_path)}")
        else:
            print(f"Warning: No </body> tag found in {os.path.basename(file_path)}")

print(f"Successfully added scroll animations to {count} files.")
