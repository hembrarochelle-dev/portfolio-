import re

with open('organic.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Insert CSS
css = """
        .gallery-wrapper {
            position: relative;
            max-height: 1240px;
            overflow: hidden;
            transition: max-height 0.8s ease-in-out;
        }
        @media (max-width: 1024px) {
            .gallery-wrapper { max-height: 1280px; }
        }
        @media (max-width: 768px) {
            .gallery-wrapper { max-height: 1400px; }
        }
        .gallery-wrapper.expanded {
            max-height: 10000px;
        }
        .gallery-gradient {
            position: absolute;
            bottom: 0;
            left: 0;
            width: 100%;
            height: 250px;
            background: linear-gradient(to top, #f0f2f5 10%, rgba(240, 242, 245, 0) 100%);
            pointer-events: none;
            transition: opacity 0.5s ease;
        }
        .gallery-wrapper.expanded .gallery-gradient {
            opacity: 0;
            pointer-events: none;
        }
    </style>
"""
html = html.replace('    </style>', css)

# 2. Wrap the grid
grid_start = '<div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6 max-w-6xl mx-auto animate-slide-up" style="animation-delay: 0.2s">'
wrapper_start = '<div id="galleryContainer" class="gallery-wrapper max-w-6xl mx-auto animate-slide-up" style="animation-delay: 0.2s">\n            <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">'

if grid_start in html:
    html = html.replace(grid_start, wrapper_start)
else:
    print("WARNING: grid_start not found")

grid_end_str = """        </div>
        
        <div class="mt-20 text-center animate-fade-in" style="animation-delay: 0.5s">"""
        
wrapper_end_str = """        </div>
            <div class="gallery-gradient"></div>
        </div>
        
        <div class="mt-8 text-center animate-fade-in relative z-10" style="animation-delay: 0.5s">"""
if grid_end_str in html:
    html = html.replace(grid_end_str, wrapper_end_str)
else:
    print("WARNING: grid_end_str not found")

# 3. Replace the Follow button
btn_old = """<a href="https://www.facebook.com/ctimpact" target="_blank" class="inline-flex items-center gap-2 bg-[#1877f2] hover:bg-[#166fe5] text-white text-[15px] font-bold px-10 py-4 shadow-lg hover:shadow-xl transition-all rounded-[8px]">
                <svg width="18" height="18" viewBox="0 0 24 24" fill="#fff"><path d="M24 12.073C24 5.405 18.627 0 12 0S0 5.405 0 12.073C0 18.1 4.388 23.094 10.125 24v-8.437H7.078v-3.49h3.047V9.41c0-3.025 1.792-4.697 4.533-4.697 1.312 0 2.686.236 2.686.236v2.97h-1.514c-1.491 0-1.956.93-1.956 1.886v2.267h3.328l-.532 3.49h-2.796V24C19.612 23.094 24 18.1 24 12.073z"/></svg>
                Follow CT Impact on Facebook
            </a>"""
btn_new = """<button id="viewAllBtn" class="inline-flex items-center justify-center min-w-[200px] bg-[#1877f2] hover:bg-[#166fe5] text-white text-[15px] font-bold px-10 py-4 shadow-lg hover:shadow-xl transition-all rounded-[8px]">
                View All
            </button>"""
if btn_old in html:
    html = html.replace(btn_old, btn_new)
else:
    print("WARNING: btn_old not found")

# 4. Inject JS
js = """    <script>
        const viewAllBtn = document.getElementById('viewAllBtn');
        const galleryContainer = document.getElementById('galleryContainer');
        if (viewAllBtn && galleryContainer) {
            viewAllBtn.addEventListener('click', () => {
                const isExpanded = galleryContainer.classList.toggle('expanded');
                if (isExpanded) {
                    viewAllBtn.innerText = 'Show Less';
                } else {
                    viewAllBtn.innerText = 'View All';
                    const y = galleryContainer.getBoundingClientRect().top + window.scrollY - 100;
                    window.scrollTo({top: y, behavior: 'smooth'});
                }
            });
        }
    </script>
</body>"""
html = html.replace('</body>', js)

with open('organic.html', 'w', encoding='utf-8') as f:
    f.write(html)
print("Updated organic.html")
