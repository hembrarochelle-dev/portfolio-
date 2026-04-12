import re

with open('organic.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Update Video Mockup
old_video_block_pattern = re.compile(r'<div class="rounded-xl overflow-hidden shadow-lg border border-charcoal/5 bg-white">\s*<video[^>]+>.*?<\/video>\s*<\/div>', re.DOTALL)

new_video_block = """<div class="flex xl:justify-start justify-center">
                        <div class="relative w-[300px] h-[630px] bg-black rounded-[45px] shadow-2xl border-[12px] border-charcoal ring-1 ring-white/10 overflow-hidden flex-shrink-0">
                            <!-- Notch -->
                            <div class="absolute top-0 inset-x-0 w-[140px] h-[25px] bg-charcoal rounded-b-2xl mx-auto z-20"></div>
                            
                            <video class="w-full h-full object-cover rounded-[32px] absolute inset-0 z-10" poster="" controls playsinline>
                                <source src="assets/organic-13.mp4" type="video/mp4">
                                Your browser does not support the video tag.
                            </video>
                        </div>
                    </div>"""

if old_video_block_pattern.search(html):
    html = old_video_block_pattern.sub(new_video_block, html)
else:
    print("Warning: Could not find old video block to replace.")

# 2. Add Narrative Integration
narrative_html = """            </div>
            
            <div class="max-w-4xl mx-auto mt-24 text-center space-y-8 animate-fade-in" style="animation-delay: 0.3s">
                <p class="text-lg md:text-[21px] leading-relaxed text-[#1a1a1a] font-serif font-medium tracking-wide">
                    To drive growth for CWD Pond, I developed a multi-layered DIY promotion strategy designed to convert casual scrollers into active customers. By condensing complex construction into a high-energy 1-minute timelapse, we removed the "intimidation factor" of pond building, using Carl’s on-camera updates to establish human trust and expert authority.
                </p>
                <p class="text-lg md:text-[21px] leading-relaxed text-[#1a1a1a] font-serif font-medium tracking-wide">
                    The results were immediate: we achieved 100,000+ views and 87,467 unique viewers by targeting high-intent gardeners and koi enthusiasts. By integrating strategic CTA pop-ups and maintaining a helpful, motivating tone, we successfully funneled an organic audience directly to the pond kit storefront, proving that data-driven visual storytelling is the key to scaling luxury outdoor brands.
                </p>
            </div>
"""

# The grid ends exactly where the Right Column (The Dashboard) div ends, which ends exactly where `<!-- Right Column: The Dashboard -->`'s parent grid ends.
grid_end_pattern = re.compile(r'(</div>\s*</div>\s*)(</div>\s*<div id="galleryContainer")', re.DOTALL)

# Let's cleanly find the end of the top section and insert the narrative before the galleryContainer
hero_container_end = r'(</div>\s*</div>)\s*<div id="galleryContainer"'
match = re.search(hero_container_end, html)
if match:
    # Insert narrative between the hero grid and the galleryContainer
    html = html[:match.start(1) + len(match.group(1))] + narrative_html + html[match.end(1):]
else:
    print("Warning: Could not find insertion point for narrative.")

with open('organic.html', 'w', encoding='utf-8') as f:
    f.write(html)
print("Finished update.")
