import re

with open('organic.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Update Body Background
html = re.sub(r'<body[^>]+>', '<body class="min-h-screen text-charcoal selection:bg-gold selection:text-white pt-20" style="background: linear-gradient(to bottom, rgba(197, 160, 89, 0.25) 0%, rgba(197, 160, 89, 1) 100%);">', html)

# 2. Remove gallery-gradient div
html = html.replace('<div class="gallery-gradient"></div>', '')

# 3. Replace footer background class
html = html.replace('<footer class="bg-off-white', '<footer class="bg-transparent')

# 4. Enhance footer contrast
footer_split = html.split('<footer')
if len(footer_split) == 2:
    footer = footer_split[1]
    footer = footer.replace('text-charcoal/60', 'text-[#1a1a1a]')
    footer = footer.replace('text-charcoal/40', 'text-[#1a1a1a]')
    html = footer_split[0] + '<footer' + footer

# 5. CSS Masking for gallery peek
css_pattern = re.compile(r'\.gallery-wrapper\s*\{.*?\.gallery-wrapper\.expanded \.gallery-gradient\s*\{[^}]*\}', re.DOTALL)
new_css = """        .gallery-wrapper {
            position: relative;
            max-height: 1240px;
            overflow: hidden;
            transition: max-height 0.8s ease-in-out;
            -webkit-mask-image: linear-gradient(to top, transparent 0%, black 15%);
            mask-image: linear-gradient(to top, transparent 0%, black 15%);
        }
        @media (max-width: 1024px) {
            .gallery-wrapper { max-height: 1280px; }
        }
        @media (max-width: 768px) {
            .gallery-wrapper { max-height: 1400px; }
        }
        .gallery-wrapper.expanded {
            max-height: 10000px;
            -webkit-mask-image: none;
            mask-image: none;
        }"""
html = css_pattern.sub(new_css, html)

with open('organic.html', 'w', encoding='utf-8') as f:
    f.write(html)
print("Updated organic.html to premium gold gradient")

