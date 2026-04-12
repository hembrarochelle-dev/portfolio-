import re

with open('organic.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Update the Dashboard column
dashboard_pattern = re.compile(r'<!-- Right Column: The Dashboard -->\s*<div class="space-y-4">.*?</div>\s*</div>\s*</div>\s*</div>', re.DOTALL)

# Let's cleanly find the Dashboard up to the closing tags of the grid and wrapper.
dashboard_pattern_2 = re.compile(r'<!-- Right Column: The Dashboard -->.*?</div>\s*</div>\s*</div>\s*<div class="max-w-4xl mx-auto mt-24', re.DOTALL)

# Since I know the narrative block immediately follows the grid closing div:
# `</div>\n        </div>\n            \n            <div class="max-w-4xl mx-auto mt-24`

# Let's extract and replace using a more precise target string.
def get_dashboard_replacement():
    return """<!-- Right Column: The Dashboard -->
                <div class="h-full flex flex-col justify-center space-y-6">
                    
                    <!-- Primary Metric Card -->
                    <div class="bg-white rounded-[20px] border border-[#f0f2f5] p-10 shadow-lg text-center transform hover:scale-[1.02] transition-transform">
                        <div class="text-[11px] uppercase tracking-[0.3em] text-gold font-bold mb-3">Total Performance</div>
                        <div class="text-7xl font-bold text-gray-900 tracking-tighter">100,006</div>
                        <div class="text-sm text-gray-500 font-medium mt-3 uppercase tracking-wider">Organic Views</div>
                    </div>

                    <!-- Secondary Metrics (3-column) -->
                    <div class="bg-white rounded-[20px] border border-[#f0f2f5] p-8 shadow-md">
                        <div class="grid grid-cols-3 gap-6 divide-x divide-gray-100 text-center">
                            <div>
                                <div class="text-3xl font-bold text-gray-900">87,467</div>
                                <div class="text-[11px] text-gray-500 font-medium mt-2 uppercase tracking-wider">Viewers</div>
                            </div>
                            <div>
                                <div class="text-3xl font-bold text-gray-900">437</div>
                                <div class="text-[11px] text-gray-500 font-medium mt-2 uppercase tracking-wider">Reactions</div>
                            </div>
                            <div>
                                <div class="text-3xl font-bold text-gray-900">38</div>
                                <div class="text-[11px] text-gray-500 font-medium mt-2 uppercase tracking-wider">Comments</div>
                            </div>
                        </div>
                    </div>

                    <!-- Reaction Row -->
                    <div class="bg-white rounded-[20px] border border-[#f0f2f5] p-6 shadow-md flex items-center justify-between">
                        <div class="flex items-center gap-4">
                            <span class="text-xs text-gray-500 font-bold whitespace-nowrap uppercase tracking-widest hidden sm:block">Top Reactions</span>
                            <div class="flex items-center">
                                <div class="w-10 h-10 rounded-full bg-[#1877f2] flex items-center justify-center text-lg shadow-sm ring-4 ring-white z-[70]">👍</div>
                                <div class="w-10 h-10 rounded-full bg-[#f33e58] flex items-center justify-center text-lg shadow-sm ring-4 ring-white -ml-3 z-[60]">❤️</div>
                                <div class="w-10 h-10 rounded-full bg-[#f7b928] flex items-center justify-center text-lg shadow-sm ring-4 ring-white -ml-3 z-[50]">🫂</div>
                                <div class="w-10 h-10 rounded-full bg-[#f7b928] flex items-center justify-center text-lg shadow-sm ring-4 ring-white -ml-3 z-[40]">😆</div>
                                <div class="w-10 h-10 rounded-full bg-[#f7b928] flex items-center justify-center text-lg shadow-sm ring-4 ring-white -ml-3 z-[30]">😮</div>
                            </div>
                        </div>
                        <div class="text-3xl font-bold text-gray-900">444</div>
                    </div>
                </div>
            </div>
        </div>"""

old_dash_start = "<!-- Right Column: The Dashboard -->"
old_dash_end_str = "        </div>\n            \n            <div class=\"max-w-4xl mx-auto mt-24 text-center"
if old_dash_start in html and old_dash_end_str in html:
    start_idx = html.find(old_dash_start)
    end_idx = html.find(old_dash_end_str)
    html = html[:start_idx] + get_dashboard_replacement() + html[end_idx:]
else:
    print("Warning: manual dash slice failed. Trying fallback.")
    match = re.search(r'<!-- Right Column: The Dashboard -->.*?</div>\s*</div>\s*</div>', html, re.DOTALL)
    if match:
        html = html[:match.start()] + get_dashboard_replacement() + html[match.end():]

# 2. Extract Narrative and replace
narrative_old_str_start = '<div class="max-w-4xl mx-auto mt-24 text-center'
narrative_old_str_end = '<!-- End Narrative -->' # wait I don't have this.
# Narrative goes up to <div id="galleryContainer"
narrative_pattern = re.compile(r'<div class="max-w-4xl mx-auto mt-24 text-center.*?</div>\s*<div id="galleryContainer"', re.DOTALL)

narrative_new = """
            <div class="max-w-3xl mx-auto mt-32 mb-16 text-center space-y-8 animate-fade-in" style="animation-delay: 0.3s">
                <p class="text-[20px] leading-loose text-charcoal/80 font-serif tracking-wide">
                    To drive growth for CWD Pond, I developed a multi-layered DIY promotion strategy designed to convert casual scrollers into active customers. By condensing complex construction into a high-energy <strong class="text-gold font-bold antialiased">1-minute timelapse</strong>, we removed the "intimidation factor" of pond building, using Carl’s on-camera updates to establish <strong class="text-charcoal font-extrabold antialiased">human trust</strong> and expert authority.
                </p>
                <p class="text-[20px] leading-loose text-charcoal/80 font-serif tracking-wide">
                    The results were immediate: we achieved <strong class="text-gold font-bold antialiased">100,000+ views</strong> and 87,467 unique viewers by targeting high-intent gardeners and koi enthusiasts. By integrating strategic CTA pop-ups and maintaining a helpful, motivating tone, we successfully funneled an organic audience directly to the pond kit storefront, proving that data-driven visual storytelling is the key to scaling luxury outdoor brands.
                </p>
            </div>
        <div id="galleryContainer" """

if narrative_pattern.search(html):
    html = narrative_pattern.sub(narrative_new, html)
else:
    print("Warning: narrative regex block failed.")

with open('organic.html', 'w', encoding='utf-8') as f:
    f.write(html)
print("Hero successfully rebalanced.")
