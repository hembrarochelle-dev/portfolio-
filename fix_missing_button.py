import re

with open('organic.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Remove the `.master-wrapper` CSS
html = re.sub(r'\.master-wrapper.*?mask-image: none;\s*\}', '', html, flags=re.DOTALL)

# Revert body background to original or just keep it solid #C5A059 at bottom
# We will use the overlay to cover the 12 posts and bottom reels, so the body background doesn't matter as much, 
# but it should look good. The user said: "Create a div for the Gold Gradient that covers everything below it".

# Let's find the masterGalleryContainer
container_start = html.find('<div id="masterGalleryContainer" class="master-wrapper w-full relative z-10">')
if container_start != -1:
    html = html[:container_start] + '<div id="masterGalleryContainer" class="relative w-full z-10 max-w-6xl mx-auto">' + html[container_start + len('<div id="masterGalleryContainer" class="master-wrapper w-full relative z-10">'):]

# Let's find the end of masterGalleryContainer to insert the overlay and button
# It closes right before the existing `#masterViewAllBtnWrapper`.
# Wait, the 12 static posts are nested inside `<div class="max-w-6xl mx-auto animate-slide-up mt-24">`.
# The master container currently wraps BOTH.
# Let's remove the old masterViewAllBtnWrapper and JS
html = re.sub(r'<div id="masterViewAllBtnWrapper".*?</div>', '', html, flags=re.DOTALL)
html = re.sub(r'<script>\s*const masterViewAllBtn = document.*?<\/script>', '', html, flags=re.DOTALL)

# The end of the 12 posts grid is followed by `</div>\n    </main>`
# We will place the overlay absolute div inside masterGalleryContainer.
# Wait, if masterGalleryContainer wraps everything, its `relative` means an `absolute inset-0 top-[750px]` will cover the lower half.
# 1st row = 496px. gap = 48px. half of 2nd row = 248px. Total = 792px.
overlay_html = """
        <!-- The Gold Gradient Overlay and Button -->
        <div id="goldGradientOverlay" class="absolute bottom-0 left-0 right-0 z-40 bg-[#C5A059]" style="top: 790px;">
            <div class="h-64 mt-[-64px] absolute top-0 left-0 right-0 w-full" style="background: linear-gradient(to bottom, transparent, #C5A059);"></div>
        </div>
        
        <div id="viewAllBtnWrapper" class="absolute left-0 right-0 z-50 flex justify-center w-full" style="top: 790px; margin-top: -30px;">
            <button id="viewAllBtn" class="btn-gold inline-flex items-center justify-center min-w-[200px] text-sm font-bold tracking-[0.2em] px-12 py-5 shadow-2xl rounded-full">
                VIEW ALL
            </button>
        </div>"""

end_pattern = re.compile(r'</div>\s*</main>')
if end_pattern.search(html):
    html = end_pattern.sub(overlay_html + '\n        </div>\n    </main>', html)
else:
    print("Warning: regex failed to find end of masterGalleryContainer")

js_html = """
    <script>
        const viewAllBtn = document.getElementById('viewAllBtn');
        const overlay = document.getElementById('goldGradientOverlay');
        const wrapper = document.getElementById('viewAllBtnWrapper');
        
        if (viewAllBtn && overlay && wrapper) {
            viewAllBtn.addEventListener('click', () => {
                overlay.style.display = 'none';
                wrapper.style.display = 'none';
            });
        }
    </script>
"""
html = html.replace('</body>', js_html + '\n</body>')

with open('organic.html', 'w', encoding='utf-8') as f:
    f.write(html)
print("Overlay fixed.")
