import re

with open('organic.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Update Body Background
html = html.replace('body class="bg-[#f0f2f5] text-charcoal selection:bg-gold selection:text-white pt-20"', 
                    'body class="bg-gradient-to-b from-white to-gold/10 min-h-screen text-charcoal selection:bg-gold selection:text-white pt-20"')

# 2. Add btn-gold CSS if not present
if '.btn-gold' not in html:
    css_injection = """
        .btn-gold { background-color: #C5A059; color: white; transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1); }
        .btn-gold:hover { background-color: #1A1A1A; transform: translateY(-2px); box-shadow: 0 4px 12px rgba(0,0,0,0.1); }
    """
    html = html.replace('</style>', css_injection + '\n    </style>')

# 3. Update Gallery Gradient
# original: background: linear-gradient(to top, #f0f2f5 10%, rgba(240, 242, 245, 0) 100%);
# the bottom of the page is gold/10 (#C5A059 at 10%). That mixes with white. So it's very light tan.
# rgba(197, 160, 89, 0.1) mixed with white is approximately #FAF7F2.
new_gradient = "background: linear-gradient(to top, #FAF7F2 15%, rgba(250, 247, 242, 0) 100%);"
html = re.sub(r'background: linear-gradient\(to top, #f0f2f5 10%, rgba\(240, 242, 245, 0\) 100%\);', new_gradient, html)

# 4. Update Header Typography
old_header = """<div class="text-center mb-12 animate-fade-in">
            <h1 class="text-4xl sm:text-5xl font-bold text-gray-900 mb-3 font-serif">Organic Posts</h1>
            <p class="text-gray-500 font-light text-[15px]">A scroll-stopping social media design</p>
        </div>"""
new_header = """<div class="max-w-4xl text-center mx-auto mb-16 animate-fade-in">
            <span class="text-gold font-medium tracking-[0.3em] uppercase text-sm block mb-6">Social Media Strategy</span>
            <h1 class="text-6xl md:text-8xl font-serif font-medium leading-tight mb-8">
                Organic <span class="italic text-gold">Posts.</span>
            </h1>
            <p class="text-lg md:text-xl text-charcoal/60 max-w-2xl mx-auto mb-10 font-light">
                A scroll-stopping social media design.
            </p>
        </div>"""
html = html.replace(old_header, new_header)

# 5. Update Hashtag / Links Colors in Cards
html = html.replace('text-[#1877f2]', 'text-gold')
html = html.replace('hover:text-[#1877f2]', 'hover:text-gold')

# 6. Update View All Button
btn_old = """<button id="viewAllBtn" class="inline-flex items-center justify-center min-w-[200px] bg-[#1877f2] hover:bg-[#166fe5] text-white text-[15px] font-bold px-10 py-4 shadow-lg hover:shadow-xl transition-all rounded-[8px]">
                View All
            </button>"""
btn_new = """<button id="viewAllBtn" class="btn-gold inline-flex items-center justify-center min-w-[200px] text-sm font-bold tracking-[0.2em] uppercase px-12 py-5 shadow-lg border border-transparent hover:border-charcoal/10 rounded-sm">
                View All
            </button>"""
html = html.replace(btn_old, btn_new)

with open('organic.html', 'w', encoding='utf-8') as f:
    f.write(html)
print("Applied Home Branding.")
