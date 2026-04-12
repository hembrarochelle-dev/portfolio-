import re

with open('organic.html', 'r', encoding='utf-8') as f:
    html = f.read()

old_header = """<div class="max-w-4xl text-center mx-auto mb-16 animate-fade-in">
            <span class="text-gold font-medium tracking-[0.3em] uppercase text-sm block mb-6">Social Media Strategy</span>
            <h1 class="text-6xl md:text-8xl font-serif font-medium leading-tight mb-8">
                Organic <span class="italic text-gold">Posts.</span>
            </h1>
            <p class="text-lg md:text-xl text-charcoal/60 max-w-2xl mx-auto mb-10 font-light">
                A scroll-stopping social media design.
            </p>
        </div>"""

new_header = """<div class="max-w-6xl mx-auto mb-24 animate-fade-in pt-8">
            <div class="grid lg:grid-cols-2 gap-16 items-center">
                <!-- Left Column -->
                <div class="space-y-10">
                    <div>
                        <span class="text-gold font-medium tracking-[0.3em] uppercase text-sm block mb-4">Social Media Strategy</span>
                        <h1 class="text-5xl md:text-7xl font-serif font-medium leading-tight mb-4 text-charcoal">
                            Organic <span class="italic text-gold">Posts.</span>
                        </h1>
                        <p class="text-lg text-charcoal/60 font-light">
                            A scroll-stopping social media design
                        </p>
                    </div>
                    
                    <div class="rounded-xl overflow-hidden shadow-lg border border-charcoal/5 bg-white">
                        <video class="w-full h-auto object-cover" autoplay loop muted playsinline>
                            <source src="assets/organic-13.mp4" type="video/mp4">
                            Your browser does not support the video tag.
                        </video>
                    </div>
                </div>

                <!-- Right Column: The Dashboard -->
                <div class="space-y-4">
                    <!-- Earnings Card -->
                    <div class="bg-white rounded-xl border border-[#f0f2f5] p-6 shadow-md">
                        <div class="text-4xl font-bold text-gray-900">$12.90</div>
                        <div class="text-xs text-gray-500 mt-2 uppercase tracking-widest font-semibold">approx. earnings</div>
                    </div>

                    <!-- Viewership Card -->
                    <div class="bg-white rounded-xl border border-[#f0f2f5] p-6 shadow-md flex justify-between items-center">
                        <div class="flex-1">
                            <div class="text-3xl font-bold text-gray-900">100,006</div>
                            <div class="text-sm text-gray-500 font-medium mt-1">Views</div>
                        </div>
                        <div class="w-px h-12 bg-gray-100 mx-4"></div>
                        <div class="flex-1">
                            <div class="text-3xl font-bold text-gray-900">87,467</div>
                            <div class="text-sm text-gray-500 font-medium mt-1">Viewers</div>
                        </div>
                    </div>

                    <!-- Engagement Grid -->
                    <div class="bg-white rounded-xl border border-[#f0f2f5] p-6 shadow-md">
                        <div class="grid grid-cols-2 gap-y-6 gap-x-4">
                            <div>
                                <div class="text-2xl font-bold text-gray-900">437</div>
                                <div class="text-sm text-gray-500 font-medium mt-1">Reactions</div>
                            </div>
                            <div>
                                <div class="text-2xl font-bold text-gray-900">1,462</div>
                                <div class="text-sm text-gray-500 font-medium mt-1">Clicks</div>
                            </div>
                            <div>
                                <div class="text-2xl font-bold text-gray-900">38</div>
                                <div class="text-sm text-gray-500 font-medium mt-1">Comments</div>
                            </div>
                            <div>
                                <div class="text-2xl font-bold text-gray-900">0</div>
                                <div class="text-sm text-gray-500 font-medium mt-1">Shares</div>
                            </div>
                        </div>
                    </div>

                    <!-- Reaction Row -->
                    <div class="bg-white rounded-xl border border-[#f0f2f5] p-6 shadow-md flex items-center justify-between">
                        <div class="flex items-center gap-4">
                            <div class="flex items-center">
                                <div class="w-8 h-8 rounded-full bg-[#1877f2] flex items-center justify-center text-sm shadow-sm ring-2 ring-white z-[70]">👍</div>
                                <div class="w-8 h-8 rounded-full bg-[#f33e58] flex items-center justify-center text-sm shadow-sm ring-2 ring-white -ml-2 z-[60]">❤️</div>
                                <div class="w-8 h-8 rounded-full bg-[#f7b928] flex items-center justify-center text-sm shadow-sm ring-2 ring-white -ml-2 z-[50]">🫂</div>
                                <div class="w-8 h-8 rounded-full bg-[#f7b928] flex items-center justify-center text-sm shadow-sm ring-2 ring-white -ml-2 z-[40]">😆</div>
                                <div class="w-8 h-8 rounded-full bg-[#f7b928] flex items-center justify-center text-sm shadow-sm ring-2 ring-white -ml-2 z-[30]">😮</div>
                                <div class="w-8 h-8 rounded-full bg-[#f7b928] flex items-center justify-center text-sm shadow-sm ring-2 ring-white -ml-2 z-[20]">😢</div>
                                <div class="w-8 h-8 rounded-full bg-[#e9710f] flex items-center justify-center text-sm shadow-sm ring-2 ring-white -ml-2 z-[10]">😡</div>
                            </div>
                        </div>
                        <div class="text-2xl font-bold text-gray-900">444</div>
                    </div>
                </div>
            </div>
        </div>"""

if old_header in html:
    html = html.replace(old_header, new_header)
else:
    print("Warning: could not find old header")

with open('organic.html', 'w', encoding='utf-8') as f:
    f.write(html)
