import re

with open('organic.html', 'r', encoding='utf-8') as f:
    html = f.read()

# I will define the new header + flex hero replacement
new_hero = """<div class="max-w-6xl mx-auto mb-24 animate-fade-in pt-8">
            
            <!-- Full-Width Header -->
            <div class="mb-14 text-center lg:text-left">
                <span class="text-gold font-medium tracking-[0.3em] uppercase text-sm block mb-4">Social Media Strategy</span>
                <h1 class="text-5xl md:text-7xl font-serif font-medium leading-tight mb-4 text-charcoal">
                    Organic <span class="italic text-gold">Posts.</span>
                </h1>
                <p class="text-lg text-charcoal/60 font-light">
                    A scroll-stopping social media design
                </p>
            </div>

            <div class="flex flex-col lg:flex-row items-center justify-center lg:justify-between gap-16">
                <!-- Left Column: iPhone Mockup -->
                <div class="flex-shrink-0">
                    <div class="relative w-[300px] h-[630px] bg-black rounded-[45px] shadow-2xl border-[12px] border-charcoal ring-1 ring-white/10 overflow-hidden">
                        <!-- Notch -->
                        <div class="absolute top-0 inset-x-0 w-[140px] h-[25px] bg-charcoal rounded-b-2xl mx-auto z-20"></div>
                        
                        <video class="w-full h-full object-cover rounded-[32px] absolute inset-0 z-10" poster="" controls playsinline>
                            <source src="assets/organic-13.mp4" type="video/mp4">
                            Your browser does not support the video tag.
                        </video>
                    </div>
                </div>

                <!-- Right Column: The Dashboard -->
                <div class="w-full lg:max-w-xl flex flex-col justify-center space-y-8">
                    
                    <!-- Primary Metric Card -->
                    <div class="bg-white rounded-[24px] border border-[#f0f2f5] p-12 shadow-lg text-center transform hover:scale-[1.02] transition-transform">
                        <div class="text-xs uppercase tracking-[0.3em] text-gold font-bold mb-4">Total Performance</div>
                        <div class="text-[5.5rem] leading-none font-bold text-gray-900 tracking-tighter">100,006</div>
                        <div class="text-[15px] text-gray-500 font-medium mt-4 uppercase tracking-widest">Organic Views</div>
                    </div>

                    <!-- Secondary Metrics (3-column) -->
                    <div class="bg-white rounded-[24px] border border-[#f0f2f5] p-10 shadow-md">
                        <div class="grid grid-cols-3 gap-6 divide-x divide-gray-100 text-center">
                            <div>
                                <div class="text-4xl font-bold text-gray-900">87,467</div>
                                <div class="text-xs text-gray-500 font-bold mt-2 uppercase tracking-wider">Viewers</div>
                            </div>
                            <div>
                                <div class="text-4xl font-bold text-gray-900">437</div>
                                <div class="text-xs text-gray-500 font-bold mt-2 uppercase tracking-wider">Reactions</div>
                            </div>
                            <div>
                                <div class="text-4xl font-bold text-gray-900">38</div>
                                <div class="text-xs text-gray-500 font-bold mt-2 uppercase tracking-wider">Comments</div>
                            </div>
                        </div>
                    </div>

                    <!-- Reaction Row -->
                    <div class="bg-white rounded-[24px] border border-[#f0f2f5] p-8 shadow-md flex items-center justify-between">
                        <div class="flex items-center gap-6">
                            <span class="text-[13px] text-gray-500 font-bold whitespace-nowrap uppercase tracking-widest hidden sm:block">Top Reactions</span>
                            <div class="flex items-center">
                                <div class="w-12 h-12 rounded-full bg-[#1877f2] flex items-center justify-center text-xl shadow-sm ring-[5px] ring-white z-[70]">👍</div>
                                <div class="w-12 h-12 rounded-full bg-[#f33e58] flex items-center justify-center text-xl shadow-sm ring-[5px] ring-white -ml-4 z-[60]">❤️</div>
                                <div class="w-12 h-12 rounded-full bg-[#f7b928] flex items-center justify-center text-xl shadow-sm ring-[5px] ring-white -ml-4 z-[50]">🫂</div>
                                <div class="w-12 h-12 rounded-full bg-[#f7b928] flex items-center justify-center text-xl shadow-sm ring-[5px] ring-white -ml-4 z-[40]">😆</div>
                                <div class="w-12 h-12 rounded-full bg-[#f7b928] flex items-center justify-center text-xl shadow-sm ring-[5px] ring-white -ml-4 z-[30]">😮</div>
                            </div>
                        </div>
                        <div class="text-4xl font-bold text-gray-900">444</div>
                    </div>
                </div>
            </div>
        </div>"""

# Match the entire hero section up to the Narrative closure
match = re.search(r'<div class="max-w-6xl mx-auto mb-24 animate-fade-in pt-8">.*?</div>.*?</div>.*?</div>.*?</div>.*?</div>.*?</div>.*?</div>.*?</div>', html, re.DOTALL)
# It's safer to use a very robust bounds match
# The hero block starts with <div class="max-w-6xl mx-auto mb-24 animate-fade-in pt-8">
# And the next thing is <div class="max-w-3xl mx-auto mt-32
hero_pattern = re.compile(r'<div class="max-w-6xl mx-auto mb-24 animate-fade-in pt-8">.*?(?=<div class="max-w-3xl mx-auto mt-32 mb-16 text-center space-y-8)', re.DOTALL)

if hero_pattern.search(html):
    html = hero_pattern.sub(new_hero + '\n            \n            ', html)
else:
    print("Warning: regex hero substitution failed")

with open('organic.html', 'w', encoding='utf-8') as f:
    f.write(html)
print("Hero successfully aligned.")
