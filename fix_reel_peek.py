import re

with open('organic.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Update Body Background
# Make the gradient hit 100% opacity around 1800px (midpoint of the second reel row).
new_bg = 'style="background: linear-gradient(to bottom, rgba(197, 160, 89, 0.03) 0px, rgba(197, 160, 89, 1) 1800px);"'
html = re.sub(r'style="background: linear-gradient[^"]+"', new_bg, html)

# 2. Add .reel-wrapper CSS
reel_css = """
        .reel-wrapper {
            position: relative;
            max-height: 800px; /* Exact height for Top row (496) + gap (48) + half of second row (250) roughly */
            overflow: hidden;
            transition: max-height 0.8s ease-in-out;
            -webkit-mask-image: linear-gradient(to top, transparent 0%, black 25%);
            mask-image: linear-gradient(to top, transparent 0%, black 25%);
        }
        .reel-wrapper.expanded {
            max-height: 4000px;
            -webkit-mask-image: none;
            mask-image: none;
        }
"""
if '.reel-wrapper' not in html:
    html = html.replace('</style>', reel_css + '    </style>')

# 3. Find the 3x3 Grid and Wrap it, then add a View All button over it
# The grid is: <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-12 max-w-5xl mx-auto">
grid_start = '<div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-12 max-w-5xl mx-auto">'
wrapper_start = '<div id="reelGalleryContainer" class="reel-wrapper w-full relative z-10">\n            <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-12 max-w-5xl mx-auto">'
html = html.replace(grid_start, wrapper_start, 1)

# Find where the reels grid ends.
end_of_reels_pattern = re.compile(r'(<iframe src="https://www\.facebook\.com/plugins/video\.php\?height=476&href=https%3A%2F%2Fwww\.facebook\.com%2Freel%2F1239078711698661%2F.*?</iframe>\s*</div>\s*</div>\s*</div>)')
# The last </div> ends the 9th grid item. I need to close the `grid` div and the `reel-wrapper` div.
# Currently it just closes the `grid` div somewhere, wait. In run_reels.py I generated:
#             </div> # closes the grid
# Since I replaced `<div class="grid...` with wrapper+grid, the grid closes right after the 9th item.
# So I should find `            </div>\n        <!-- The 12 Organic Posts -->`
# Or better, just replace the closing tag of the grid.
match = re.search(r'</div>\s*<!-- The 12 Organic Posts -->', html)
if match:
    # Insert reel-wrapper closure and the new button
    reel_btn_html = """</div>
        </div>
        
        <div id="reelViewAllBtnWrapper" class="relative z-50 text-center -mt-32 mb-32 h-0 flex items-visible justify-center group overflow-visible">
            <button id="reelViewAllBtn" class="btn-gold inline-flex items-center justify-center min-w-[200px] text-sm font-bold tracking-[0.2em] uppercase px-12 py-5 shadow-2xl border border-white/20 hover:border-charcoal/10 rounded-full transform transition-all translate-y-[-50%]">
                View All Reels
            </button>
        </div>"""
    html = html[:match.start()] + reel_btn_html + html[match.start() + 6:]
else:
    print("Warning: could not find end of reel grid")

# 4. Inject JS for the new Button
js = """    <script>
        const reelViewAllBtn = document.getElementById('reelViewAllBtn');
        const reelGalleryContainer = document.getElementById('reelGalleryContainer');
        if (reelViewAllBtn && reelGalleryContainer) {
            reelViewAllBtn.addEventListener('click', () => {
                const isExpanded = reelGalleryContainer.classList.toggle('expanded');
                if (isExpanded) {
                    reelViewAllBtn.innerText = 'Show Less Reels';
                } else {
                    reelViewAllBtn.innerText = 'View All Reels';
                    const y = reelGalleryContainer.getBoundingClientRect().top + window.scrollY - 100;
                    window.scrollTo({top: y, behavior: 'smooth'});
                }
            });
        }
    </script>"""

if 'reelViewAllBtn' not in html[html.rfind('<script>'):]:
    html = html.replace('</body>', js + '\n</body>')

with open('organic.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("Applied 'Half-Row' Fade and View All logic")
