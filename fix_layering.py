import re

with open('organic.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Update CSS
master_css = """
        .master-wrapper {
            position: relative;
            max-height: 800px;
            overflow: hidden;
            transition: max-height 1.2s ease-in-out;
            -webkit-mask-image: linear-gradient(to top, transparent 0%, black 25%);
            mask-image: linear-gradient(to top, transparent 0%, black 25%);
        }
        .master-wrapper.expanded {
            max-height: 12000px;
            -webkit-mask-image: none;
            mask-image: none;
        }
"""
if '.master-wrapper' not in html:
    html = html.replace('</style>', master_css + '    </style>')

# Replace reelGalleryContainer to masterGalleryContainer
html = html.replace('id="reelGalleryContainer" class="reel-wrapper', 'id="masterGalleryContainer" class="master-wrapper')

# Remove the reelViewAllBtnWrapper and the closing tag for the reelGalleryContainer
pattern_mid = re.compile(r'</div>\s*</div>\s*<div id="reelViewAllBtnWrapper".*?</button>\s*</div>', re.DOTALL)
html = pattern_mid.sub('</div>\n', html)

# Remove the galleryContainer id and class
html = html.replace('id="galleryContainer" class="gallery-wrapper max-w-6xl mx-auto animate-slide-up mt-24"', 'class="max-w-6xl mx-auto animate-slide-up mt-24"')

# Wrap the View All button that appears after the 12 posts.
# Wait, the 12 Posts ends with a </div> which now closes the masterGalleryContainer!
# Let's replace the viewAllBtnWrapper at the end with the perfectly placed master button!
master_btn = """        </div>
        
        <div id="masterViewAllBtnWrapper" class="relative z-[100] text-center -mt-32 mb-40 h-0 flex items-visible justify-center group overflow-visible">
            <button id="masterViewAllBtn" class="btn-gold inline-flex items-center justify-center min-w-[200px] text-sm font-bold tracking-[0.2em] uppercase px-12 py-5 shadow-2xl border border-white/20 hover:border-charcoal/10 rounded-full transform transition-all translate-y-[-50%] hover:scale-105">
                View All Content
            </button>
        </div>"""

# Replace the existing viewAllBtnWrapper
btn_end_pattern = re.compile(r'\s*</div>\s*<div id="viewAllBtnWrapper".*?</button>\s*</div>', re.DOTALL)
html = btn_end_pattern.sub(master_btn, html)

# Update Javascript
js = """
    <script>
        const masterViewAllBtn = document.getElementById('masterViewAllBtn');
        const masterGalleryContainer = document.getElementById('masterGalleryContainer');
        if (masterViewAllBtn && masterGalleryContainer) {
            masterViewAllBtn.addEventListener('click', () => {
                const isExpanded = masterGalleryContainer.classList.toggle('expanded');
                if (isExpanded) {
                    masterViewAllBtn.innerText = 'Show Less';
                } else {
                    masterViewAllBtn.innerText = 'View All Content';
                    const y = masterGalleryContainer.getBoundingClientRect().top + window.scrollY - 100;
                    window.scrollTo({top: y, behavior: 'smooth'});
                }
            });
        }
    </script>
"""
# Strip any existing old scripts matching 'reelViewAllBtn' or 'viewAllBtn'
html = re.sub(r'<script>\s*const reelViewAllBtn.*?<\/script>', '', html, flags=re.DOTALL)
html = re.sub(r'<script>\s*const viewAllBtn.*?<\/script>', '', html, flags=re.DOTALL)

# Add the new JS
html = html.replace('</body>', js + '\n</body>')

with open('organic.html', 'w', encoding='utf-8') as f:
    f.write(html)
print("Applied master layering fix")
