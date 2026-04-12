import re

with open('organic.html', 'r', encoding='utf-8') as f:
    html = f.read()

# I will replace <div id="galleryContainer" ... up to the "View All" button container.
# The previous structure:
#         <div id="galleryContainer"  class="gallery-wrapper max-w-6xl mx-auto animate-slide-up" style="animation-delay: 0.2s">
#             <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
# ... [post cards] ...
#         </div>
#             <div class="gallery-gradient"></div>
#         </div>
#         
#         <div class="mt-8 text-center animate-fade-in relative z-10" style="animation-delay: 0.5s">
#             <button id="viewAllBtn"...</button>
#         </div>

iframes = [
    '<iframe src="https://www.facebook.com/plugins/video.php?height=476&href=https%3A%2F%2Fwww.facebook.com%2Freel%2F926578043390431%2F&show_text=false&width=267&t=0" width="267" height="476" style="border:none;overflow:hidden" scrolling="no" frameborder="0" allowfullscreen="true" allow="autoplay; clipboard-write; encrypted-media; picture-in-picture; web-share" allowFullScreen="true"></iframe>',
    '<iframe src="https://www.facebook.com/plugins/video.php?height=476&href=https%3A%2F%2Fwww.facebook.com%2Freel%2F1443318164187170%2F&show_text=false&width=267&t=0" width="267" height="476" style="border:none;overflow:hidden" scrolling="no" frameborder="0" allowfullscreen="true" allow="autoplay; clipboard-write; encrypted-media; picture-in-picture; web-share" allowFullScreen="true"></iframe>',
    '<iframe src="https://www.facebook.com/plugins/video.php?height=476&href=https%3A%2F%2Fwww.facebook.com%2Freel%2F3481829981965163%2F&show_text=false&width=267&t=0" width="267" height="476" style="border:none;overflow:hidden" scrolling="no" frameborder="0" allowfullscreen="true" allow="autoplay; clipboard-write; encrypted-media; picture-in-picture; web-share" allowFullScreen="true"></iframe>',
    '<iframe src="https://www.facebook.com/plugins/video.php?height=476&href=https%3A%2F%2Fwww.facebook.com%2Freel%2F2915834078620517%2F&show_text=false&width=267&t=0" width="267" height="476" style="border:none;overflow:hidden" scrolling="no" frameborder="0" allowfullscreen="true" allow="autoplay; clipboard-write; encrypted-media; picture-in-picture; web-share" allowFullScreen="true"></iframe>',
    '<iframe src="https://www.facebook.com/plugins/video.php?height=476&href=https%3A%2F%2Fwww.facebook.com%2Freel%2F1720579642057754%2F&show_text=false&width=267&t=0" width="267" height="476" style="border:none;overflow:hidden" scrolling="no" frameborder="0" allowfullscreen="true" allow="autoplay; clipboard-write; encrypted-media; picture-in-picture; web-share" allowFullScreen="true"></iframe>',
    '<iframe src="https://www.facebook.com/plugins/video.php?height=476&href=https%3A%2F%2Fwww.facebook.com%2Freel%2F26918074454466982%2F&show_text=false&width=267&t=0" width="267" height="476" style="border:none;overflow:hidden" scrolling="no" frameborder="0" allowfullscreen="true" allow="autoplay; clipboard-write; encrypted-media; picture-in-picture; web-share" allowFullScreen="true"></iframe>',
    '<iframe src="https://www.facebook.com/plugins/video.php?height=476&href=https%3A%2F%2Fwww.facebook.com%2Freel%2F1485084479901978%2F&show_text=false&width=267&t=0" width="267" height="476" style="border:none;overflow:hidden" scrolling="no" frameborder="0" allowfullscreen="true" allow="autoplay; clipboard-write; encrypted-media; picture-in-picture; web-share" allowFullScreen="true"></iframe>',
    '<iframe src="https://www.facebook.com/plugins/video.php?height=476&href=https%3A%2F%2Fwww.facebook.com%2Freel%2F934494905957297%2F&show_text=false&width=267&t=0" width="267" height="476" style="border:none;overflow:hidden" scrolling="no" frameborder="0" allowfullscreen="true" allow="autoplay; clipboard-write; encrypted-media; picture-in-picture; web-share" allowFullScreen="true"></iframe>',
    '<iframe src="https://www.facebook.com/plugins/video.php?height=476&href=https%3A%2F%2Fwww.facebook.com%2Freel%2F1239078711698661%2F&show_text=false&width=267&t=0" width="267" height="476" style="border:none;overflow:hidden" scrolling="no" frameborder="0" allowfullscreen="true" allow="autoplay; clipboard-write; encrypted-media; picture-in-picture; web-share" allowFullScreen="true"></iframe>'
]

reels_html = '            <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-12 max-w-5xl mx-auto">\n'
for iframe in iframes:
    reels_html += f"""                <div class="flex justify-center transition-transform hover:-translate-y-2 duration-300">
                    <div class="relative w-[287px] h-[496px] bg-black rounded-[40px] shadow-2xl border-[10px] border-charcoal ring-1 ring-white/10 overflow-hidden flex-shrink-0">
                        <!-- Notch -->
                        <div class="absolute top-0 inset-x-0 w-[120px] h-[20px] bg-charcoal rounded-b-xl mx-auto z-20"></div>
                        <div class="w-full h-full rounded-[30px] overflow-hidden relative z-10 bg-[#1a1a1a] flex items-center justify-center">
                            {iframe}
                        </div>
                    </div>
                </div>\n"""
reels_html += '            </div>'

pattern = re.compile(r'<div id="galleryContainer".*?</button>\s*</div>', re.DOTALL)
if pattern.search(html):
    html = pattern.sub(reels_html, html)
else:
    print("Warning: regex replace failed")

# We should also remove the JS script that powered View All since it's gone
js_pattern = re.compile(r'<script>\s*const viewAllBtn = document.getElementById.*?<\/script>', re.DOTALL)
if js_pattern.search(html):
    html = js_pattern.sub('', html)

with open('organic.html', 'w', encoding='utf-8') as f:
    f.write(html)
print("Updated successfully")
