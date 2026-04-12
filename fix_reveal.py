import re

with open('organic.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Add/Update master-wrapper CSS
master_css = """
        .master-wrapper {
            position: relative;
            max-height: 860px; /* 1st row: 496 + 48 gap + half 2nd row: ~250 = ~794px. We want a bit more to center button */
            overflow: hidden;
            transition: max-height 1.2s cubic-bezier(0.25, 0.46, 0.45, 0.94);
        }
        .master-wrapper.expanded {
            max-height: 15000px;
        }
        #goldGradientOverlay {
            position: absolute;
            bottom: 0; left: 0; right: 0;
            height: 300px;
            background: linear-gradient(to bottom, transparent 0%, #C5A059 80%);
            z-index: 50;
            pointer-events: none;
            transition: opacity 0.6s ease;
        }
        .master-wrapper.expanded #goldGradientOverlay {
            opacity: 0;
        }
"""
# Ensure previous master-wrapper is stripped
html = re.sub(r'\.master-wrapper\s*\{.*?\.master-wrapper\.expanded\s*\{.*?\}', '', html, flags=re.DOTALL)
html = re.sub(r'#goldGradientOverlay\s*\{.*?\}', '', html, flags=re.DOTALL)
html = re.sub(r'\.master-wrapper\.expanded #goldGradientOverlay\s*\{.*?\}', '', html, flags=re.DOTALL)

# Insert the CSS
html = html.replace('</style>', master_css + '\n    </style>')

# 2. Update masterGalleryContainer
html = re.sub(r'<div id="masterGalleryContainer" class="[^"]+">', '<div id="masterGalleryContainer" class="master-wrapper w-full relative z-10 max-w-6xl mx-auto pb-48">', html)

# Strip out OLD viewAllBtnWrappers or overlays hanging around inside
html = re.sub(r'<!-- The Gold Gradient Overlay and Button -->.*?</div>\s*</div>', '', html, flags=re.DOTALL)
html = re.sub(r'<div id="goldGradientOverlay".*?</div>', '', html, flags=re.DOTALL)
html = re.sub(r'<div id="viewAllBtnWrapper".*?</button>\s*</div>', '', html, flags=re.DOTALL)

# 3. Add overlay INSIDE masterGalleryContainer at its bottom, and button OUTSIDE masterGalleryContainer
# The masterGalleryContainer closes with `</div>\n    </main>`. We'll just find `</main>` and put it before.
master_end = html.find('</main>')
if master_end != -1:
    new_elements = """        <div id="goldGradientOverlay"></div>
        </div>
        
        <!-- The View All Button Rides Outside The Wrapper -->
        <div id="viewAllBtnWrapper" class="relative z-[100] flex justify-center w-full transform -translate-y-48 mb-24 transition-transform duration-1000">
            <button id="viewAllBtn" class="btn-gold inline-flex items-center justify-center min-w-[200px] text-sm font-bold tracking-[0.2em] px-12 py-5 shadow-2xl rounded-full">
                VIEW ALL
            </button>
        </div>
"""
    # Wait, the </div> we add above closes masterGalleryContainer! We need to make sure we don't duplicate closing tags.
    # Replace `</div>\n    </main>` with our new elements + the `</main>`
    html = re.sub(r'</div>\s*</main>', new_elements + '    </main>', html)

# 4. JavaScript Logic Update
js_old = re.compile(r'<script>\s*const viewAllBtn =.*?<\/script>', re.DOTALL)
html = js_old.sub('', html)

js_new = """
    <script>
        const viewAllBtn = document.getElementById('viewAllBtn');
        const masterGalleryContainer = document.getElementById('masterGalleryContainer');
        const btnWrapper = document.getElementById('viewAllBtnWrapper');
        
        if (viewAllBtn && masterGalleryContainer) {
            viewAllBtn.addEventListener('click', () => {
                const isExpanded = masterGalleryContainer.classList.toggle('expanded');
                if (isExpanded) {
                    viewAllBtn.innerText = 'VIEW LESS';
                    btnWrapper.classList.remove('-translate-y-48');
                    btnWrapper.classList.add('-translate-y-12');
                } else {
                    viewAllBtn.innerText = 'VIEW ALL';
                    btnWrapper.classList.add('-translate-y-48');
                    btnWrapper.classList.remove('-translate-y-12');
                    
                    // Smooth scroll back to reveal point
                    const y = masterGalleryContainer.getBoundingClientRect().top + window.scrollY + 600;
                    window.scrollTo({top: y, behavior: 'smooth'});
                }
            });
        }
    </script>
"""
html = html.replace('</body>', js_new + '\n</body>')

with open('organic.html', 'w', encoding='utf-8') as f:
    f.write(html)
print("Updated reveal logic")
