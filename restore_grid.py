import re

gallery_html = """
        <!-- The 12 Organic Posts -->
        <div id="galleryContainer" class="gallery-wrapper max-w-6xl mx-auto animate-slide-up mt-24" style="animation-delay: 0.2s">
            <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">

            <div class="bg-white rounded-[10px] border border-gray-200 overflow-hidden flex flex-col shadow-sm hover:shadow-lg transition-shadow duration-300">
                <div class="flex items-center gap-3 px-3.5 py-3">
                    <div class="w-[38px] h-[38px] rounded-full flex items-center justify-center text-white text-[13px] font-bold shrink-0" style="background-color: #8B6914">CT</div>
                    <div class="flex-1">
                        <div class="font-bold text-[#050505] text-sm leading-tight">CT Impact</div>
                        <div class="text-xs text-[#65676b] mt-0.5">Feb 24 &middot; 🌐</div>
                    </div>
                </div>
                <img class="w-full aspect-square object-cover" src="assets/organic-1.png" alt="Post">
                <div class="px-3.5 py-3 text-[13px] text-[#050505] leading-snug flex-1">
                    Come Join Us — Strategic Synergy: Transformative Coaching for Business Titans. Monday, Feb 26 | 11 AM MT
                    <span class="block text-gold mt-1 text-xs">#StrategicSynergy #BusinessCoaching #CTImpact</span>
                </div>
                <div class="px-3.5 py-2.5 flex justify-between items-center border-t border-gray-100 text-xs text-[#65676b]">
                    <div class="flex items-center gap-1.5">
                        <div class="flex items-center"><div class="w-[18px] h-[18px] rounded-full bg-[#1877f2] border-2 border-white flex items-center justify-center text-[9px] relative z-10 -ml-1 first:ml-0">👍</div><div class="w-[18px] h-[18px] rounded-full bg-[#f33e58] border-2 border-white flex items-center justify-center text-[9px] relative z-10 -ml-1 first:ml-0">❤️</div></div>
                        <span>247</span>
                    </div>
                    <span>38 comments &middot; 91 shares</span>
                </div>
                <div class="px-2 py-2 flex items-center justify-between border-t border-gray-100">
                    <button class="flex-1 py-1.5 rounded-md text-[13px] font-semibold text-[#65676b] hover:bg-gray-100 hover:text-gold transition-colors">👍 Like</button>
                    <button class="flex-1 py-1.5 rounded-md text-[13px] font-semibold text-[#65676b] hover:bg-gray-100 hover:text-gold transition-colors">💬 Comment</button>
                    <button class="flex-1 py-1.5 rounded-md text-[13px] font-semibold text-[#65676b] hover:bg-gray-100 hover:text-gold transition-colors">↗ Share</button>
                </div>
            </div>

            <div class="bg-white rounded-[10px] border border-gray-200 overflow-hidden flex flex-col shadow-sm hover:shadow-lg transition-shadow duration-300">
                <div class="flex items-center gap-3 px-3.5 py-3">
                    <div class="w-[38px] h-[38px] rounded-full flex items-center justify-center text-white text-[13px] font-bold shrink-0" style="background-color: #8B6914">CT</div>
                    <div class="flex-1">
                        <div class="font-bold text-[#050505] text-sm leading-tight">CT Impact</div>
                        <div class="text-xs text-[#65676b] mt-0.5">2d &middot; 🌐</div>
                    </div>
                </div>
                <img class="w-full aspect-square object-cover" src="assets/organic-2.png" alt="Post">
                <div class="px-3.5 py-3 text-[13px] text-[#050505] leading-snug flex-1">
                    Upcoming FREE Webinar — Feb 26. Cultivate leadership skills, foster strategic thinking, and drive impactful change!
                    <span class="block text-gold mt-1 text-xs">#FreeWebinar #Leadership #CTImpact</span>
                </div>
                <div class="px-3.5 py-2.5 flex justify-between items-center border-t border-gray-100 text-xs text-[#65676b]">
                    <div class="flex items-center gap-1.5">
                        <div class="flex items-center"><div class="w-[18px] h-[18px] rounded-full bg-[#1877f2] border-2 border-white flex items-center justify-center text-[9px] relative z-10 -ml-1 first:ml-0">👍</div><div class="w-[18px] h-[18px] rounded-full bg-[#f33e58] border-2 border-white flex items-center justify-center text-[9px] relative z-10 -ml-1 first:ml-0">❤️</div><div class="w-[18px] h-[18px] rounded-full bg-[#f7b928] border-2 border-white flex items-center justify-center text-[9px] relative z-10 -ml-1 first:ml-0">😮</div></div>
                        <span>183</span>
                    </div>
                    <span>24 comments &middot; 62 shares</span>
                </div>
                <div class="px-2 py-2 flex items-center justify-between border-t border-gray-100">
                    <button class="flex-1 py-1.5 rounded-md text-[13px] font-semibold text-[#65676b] hover:bg-gray-100 hover:text-gold transition-colors">👍 Like</button>
                    <button class="flex-1 py-1.5 rounded-md text-[13px] font-semibold text-[#65676b] hover:bg-gray-100 hover:text-gold transition-colors">💬 Comment</button>
                    <button class="flex-1 py-1.5 rounded-md text-[13px] font-semibold text-[#65676b] hover:bg-gray-100 hover:text-gold transition-colors">↗ Share</button>
                </div>
            </div>

            <div class="bg-white rounded-[10px] border border-gray-200 overflow-hidden flex flex-col shadow-sm hover:shadow-lg transition-shadow duration-300">
                <div class="flex items-center gap-3 px-3.5 py-3">
                    <div class="w-[38px] h-[38px] rounded-full flex items-center justify-center text-white text-[13px] font-bold shrink-0" style="background-color: #d93025">CB</div>
                    <div class="flex-1">
                        <div class="font-bold text-[#050505] text-sm leading-tight">Cyberbacker Alaska</div>
                        <div class="text-xs text-[#65676b] mt-0.5">Dec 24 &middot; 🌐</div>
                    </div>
                </div>
                <img class="w-full aspect-square object-cover" src="assets/organic-3.png" alt="Post">
                <div class="px-3.5 py-3 text-[13px] text-[#050505] leading-snug flex-1">
                    Wishing you a Merry Christmas filled with joy and wonder. Thank you for your continued partnership and support!
                    <span class="block text-gold mt-1 text-xs">#HappyHolidays #Cyberbacker</span>
                </div>
                <div class="px-3.5 py-2.5 flex justify-between items-center border-t border-gray-100 text-xs text-[#65676b]">
                    <div class="flex items-center gap-1.5">
                        <div class="flex items-center"><div class="w-[18px] h-[18px] rounded-full bg-[#1877f2] border-2 border-white flex items-center justify-center text-[9px] relative z-10 -ml-1 first:ml-0">👍</div><div class="w-[18px] h-[18px] rounded-full bg-[#f33e58] border-2 border-white flex items-center justify-center text-[9px] relative z-10 -ml-1 first:ml-0">❤️</div></div>
                        <span>312</span>
                    </div>
                    <span>57 comments &middot; 28 shares</span>
                </div>
                <div class="px-2 py-2 flex items-center justify-between border-t border-gray-100">
                    <button class="flex-1 py-1.5 rounded-md text-[13px] font-semibold text-[#65676b] hover:bg-gray-100 hover:text-gold transition-colors">👍 Like</button>
                    <button class="flex-1 py-1.5 rounded-md text-[13px] font-semibold text-[#65676b] hover:bg-gray-100 hover:text-gold transition-colors">💬 Comment</button>
                    <button class="flex-1 py-1.5 rounded-md text-[13px] font-semibold text-[#65676b] hover:bg-gray-100 hover:text-gold transition-colors">↗ Share</button>
                </div>
            </div>

            <div class="bg-white rounded-[10px] border border-gray-200 overflow-hidden flex flex-col shadow-sm hover:shadow-lg transition-shadow duration-300">
                <div class="flex items-center gap-3 px-3.5 py-3">
                    <div class="w-[38px] h-[38px] rounded-full flex items-center justify-center text-white text-[13px] font-bold shrink-0" style="background-color: #8B6914">CT</div>
                    <div class="flex-1">
                        <div class="font-bold text-[#050505] text-sm leading-tight">CT Impact</div>
                        <div class="text-xs text-[#65676b] mt-0.5">Mar 18 &middot; 🌐</div>
                    </div>
                </div>
                <img class="w-full aspect-square object-cover" src="assets/organic-4.png" alt="Post">
                <div class="px-3.5 py-3 text-[13px] text-[#050505] leading-snug flex-1">
                    Message to Mission Summit — FREE 14-Day Online Summit. Turn your heartfelt message into a powerful mission! March 18–31.
                    <span class="block text-gold mt-1 text-xs">#MessageToMission #OnlineSummit</span>
                </div>
                <div class="px-3.5 py-2.5 flex justify-between items-center border-t border-gray-100 text-xs text-[#65676b]">
                    <div class="flex items-center gap-1.5">
                        <div class="flex items-center"><div class="w-[18px] h-[18px] rounded-full bg-[#1877f2] border-2 border-white flex items-center justify-center text-[9px] relative z-10 -ml-1 first:ml-0">👍</div><div class="w-[18px] h-[18px] rounded-full bg-[#f33e58] border-2 border-white flex items-center justify-center text-[9px] relative z-10 -ml-1 first:ml-0">❤️</div><div class="w-[18px] h-[18px] rounded-full bg-[#f7b928] border-2 border-white flex items-center justify-center text-[9px] relative z-10 -ml-1 first:ml-0">😮</div></div>
                        <span>421</span>
                    </div>
                    <span>74 comments &middot; 153 shares</span>
                </div>
                <div class="px-2 py-2 flex items-center justify-between border-t border-gray-100">
                    <button class="flex-1 py-1.5 rounded-md text-[13px] font-semibold text-[#65676b] hover:bg-gray-100 hover:text-gold transition-colors">👍 Like</button>
                    <button class="flex-1 py-1.5 rounded-md text-[13px] font-semibold text-[#65676b] hover:bg-gray-100 hover:text-gold transition-colors">💬 Comment</button>
                    <button class="flex-1 py-1.5 rounded-md text-[13px] font-semibold text-[#65676b] hover:bg-gray-100 hover:text-gold transition-colors">↗ Share</button>
                </div>
            </div>

            <div class="bg-white rounded-[10px] border border-gray-200 overflow-hidden flex flex-col shadow-sm hover:shadow-lg transition-shadow duration-300">
                <div class="flex items-center gap-3 px-3.5 py-3">
                    <div class="w-[38px] h-[38px] rounded-full flex items-center justify-center text-white text-[13px] font-bold shrink-0" style="background-color: #8B6914">CT</div>
                    <div class="flex-1">
                        <div class="font-bold text-[#050505] text-sm leading-tight">CT Impact</div>
                        <div class="text-xs text-[#65676b] mt-0.5">Mar 19 &middot; 🌐</div>
                    </div>
                </div>
                <img class="w-full aspect-square object-cover" src="assets/organic-5.png" alt="Post">
                <div class="px-3.5 py-3 text-[13px] text-[#050505] leading-snug flex-1">
                    March 21 Speakers — Jake Clendenning & Courtney Kaplan at the FREE Message to Mission Online Speaker Summit!
                    <span class="block text-gold mt-1 text-xs">#MessageToMission #Speakers #CTImpact</span>
                </div>
                <div class="px-3.5 py-2.5 flex justify-between items-center border-t border-gray-100 text-xs text-[#65676b]">
                    <div class="flex items-center gap-1.5">
                        <div class="flex items-center"><div class="w-[18px] h-[18px] rounded-full bg-[#1877f2] border-2 border-white flex items-center justify-center text-[9px] relative z-10 -ml-1 first:ml-0">👍</div><div class="w-[18px] h-[18px] rounded-full bg-[#f33e58] border-2 border-white flex items-center justify-center text-[9px] relative z-10 -ml-1 first:ml-0">❤️</div></div>
                        <span>198</span>
                    </div>
                    <span>31 comments &middot; 77 shares</span>
                </div>
                <div class="px-2 py-2 flex items-center justify-between border-t border-gray-100">
                    <button class="flex-1 py-1.5 rounded-md text-[13px] font-semibold text-[#65676b] hover:bg-gray-100 hover:text-gold transition-colors">👍 Like</button>
                    <button class="flex-1 py-1.5 rounded-md text-[13px] font-semibold text-[#65676b] hover:bg-gray-100 hover:text-gold transition-colors">💬 Comment</button>
                    <button class="flex-1 py-1.5 rounded-md text-[13px] font-semibold text-[#65676b] hover:bg-gray-100 hover:text-gold transition-colors">↗ Share</button>
                </div>
            </div>

            <div class="bg-white rounded-[10px] border border-gray-200 overflow-hidden flex flex-col shadow-sm hover:shadow-lg transition-shadow duration-300">
                <div class="flex items-center gap-3 px-3.5 py-3">
                    <div class="w-[38px] h-[38px] rounded-full flex items-center justify-center text-white text-[13px] font-bold shrink-0" style="background-color: #8B6914">CT</div>
                    <div class="flex-1">
                        <div class="font-bold text-[#050505] text-sm leading-tight">CT Impact</div>
                        <div class="text-xs text-[#65676b] mt-0.5">Mar 20 &middot; 🌐</div>
                    </div>
                </div>
                <img class="w-full aspect-square object-cover" src="assets/organic-6.png" alt="Post">
                <div class="px-3.5 py-3 text-[13px] text-[#050505] leading-snug flex-1">
                    The FREE Message to Mission Summit runs March 18–31. Join us on a transformative journey — turn your message into a mission!
                    <span class="block text-gold mt-1 text-xs">#MessageToMission #FreeEvent #CTImpact</span>
                </div>
                <div class="px-3.5 py-2.5 flex justify-between items-center border-t border-gray-100 text-xs text-[#65676b]">
                    <div class="flex items-center gap-1.5">
                        <div class="flex items-center"><div class="w-[18px] h-[18px] rounded-full bg-[#1877f2] border-2 border-white flex items-center justify-center text-[9px] relative z-10 -ml-1 first:ml-0">👍</div><div class="w-[18px] h-[18px] rounded-full bg-[#f33e58] border-2 border-white flex items-center justify-center text-[9px] relative z-10 -ml-1 first:ml-0">❤️</div></div>
                        <span>265</span>
                    </div>
                    <span>45 comments &middot; 102 shares</span>
                </div>
                <div class="px-2 py-2 flex items-center justify-between border-t border-gray-100">
                    <button class="flex-1 py-1.5 rounded-md text-[13px] font-semibold text-[#65676b] hover:bg-gray-100 hover:text-gold transition-colors">👍 Like</button>
                    <button class="flex-1 py-1.5 rounded-md text-[13px] font-semibold text-[#65676b] hover:bg-gray-100 hover:text-gold transition-colors">💬 Comment</button>
                    <button class="flex-1 py-1.5 rounded-md text-[13px] font-semibold text-[#65676b] hover:bg-gray-100 hover:text-gold transition-colors">↗ Share</button>
                </div>
            </div>

            <div class="bg-white rounded-[10px] border border-gray-200 overflow-hidden flex flex-col shadow-sm hover:shadow-lg transition-shadow duration-300">
                <div class="flex items-center gap-3 px-3.5 py-3">
                    <div class="w-[38px] h-[38px] rounded-full flex items-center justify-center text-white text-[13px] font-bold shrink-0" style="background-color: #8B6914">CT</div>
                    <div class="flex-1">
                        <div class="font-bold text-[#050505] text-sm leading-tight">CT Impact</div>
                        <div class="text-xs text-[#65676b] mt-0.5">4d &middot; 🌐</div>
                    </div>
                </div>
                <img class="w-full aspect-square object-cover" src="assets/organic-7.png" alt="Post">
                <div class="px-3.5 py-3 text-[13px] text-[#050505] leading-snug flex-1">
                    Follow us on Social Media! Stay updated on all our events and exchange messages with us. Links in caption!
                    <span class="block text-gold mt-1 text-xs">#CTImpact #SocialMedia #Leadership</span>
                </div>
                <div class="px-3.5 py-2.5 flex justify-between items-center border-t border-gray-100 text-xs text-[#65676b]">
                    <div class="flex items-center gap-1.5">
                        <div class="flex items-center"><div class="w-[18px] h-[18px] rounded-full bg-[#1877f2] border-2 border-white flex items-center justify-center text-[9px] relative z-10 -ml-1 first:ml-0">👍</div><div class="w-[18px] h-[18px] rounded-full bg-[#f33e58] border-2 border-white flex items-center justify-center text-[9px] relative z-10 -ml-1 first:ml-0">❤️</div></div>
                        <span>156</span>
                    </div>
                    <span>19 comments &middot; 44 shares</span>
                </div>
                <div class="px-2 py-2 flex items-center justify-between border-t border-gray-100">
                    <button class="flex-1 py-1.5 rounded-md text-[13px] font-semibold text-[#65676b] hover:bg-gray-100 hover:text-gold transition-colors">👍 Like</button>
                    <button class="flex-1 py-1.5 rounded-md text-[13px] font-semibold text-[#65676b] hover:bg-gray-100 hover:text-gold transition-colors">💬 Comment</button>
                    <button class="flex-1 py-1.5 rounded-md text-[13px] font-semibold text-[#65676b] hover:bg-gray-100 hover:text-gold transition-colors">↗ Share</button>
                </div>
            </div>

            <div class="bg-white rounded-[10px] border border-gray-200 overflow-hidden flex flex-col shadow-sm hover:shadow-lg transition-shadow duration-300">
                <div class="flex items-center gap-3 px-3.5 py-3">
                    <div class="w-[38px] h-[38px] rounded-full flex items-center justify-center text-white text-[13px] font-bold shrink-0" style="background-color: #d86c00">MR</div>
                    <div class="flex-1">
                        <div class="font-bold text-[#050505] text-sm leading-tight">Movement Rx (MRx)</div>
                        <div class="text-xs text-[#65676b] mt-0.5">May 10 &middot; 🌐</div>
                    </div>
                </div>
                <img class="w-full aspect-square object-cover" src="assets/organic-8.png" alt="Post">
                <div class="px-3.5 py-3 text-[13px] text-[#050505] leading-snug flex-1">
                    Be Well, Lead Well — 4-Day Retreat outside Colorado Springs. May 16–19, 2024. Avail it for $400!
                    <span class="block text-gold mt-1 text-xs">#BeWellLeadWell #LeadershipRetreat #MRx</span>
                </div>
                <div class="px-3.5 py-2.5 flex justify-between items-center border-t border-gray-100 text-xs text-[#65676b]">
                    <div class="flex items-center gap-1.5">
                        <div class="flex items-center"><div class="w-[18px] h-[18px] rounded-full bg-[#1877f2] border-2 border-white flex items-center justify-center text-[9px] relative z-10 -ml-1 first:ml-0">👍</div><div class="w-[18px] h-[18px] rounded-full bg-[#f33e58] border-2 border-white flex items-center justify-center text-[9px] relative z-10 -ml-1 first:ml-0">❤️</div></div>
                        <span>289</span>
                    </div>
                    <span>43 comments &middot; 87 shares</span>
                </div>
                <div class="px-2 py-2 flex items-center justify-between border-t border-gray-100">
                    <button class="flex-1 py-1.5 rounded-md text-[13px] font-semibold text-[#65676b] hover:bg-gray-100 hover:text-gold transition-colors">👍 Like</button>
                    <button class="flex-1 py-1.5 rounded-md text-[13px] font-semibold text-[#65676b] hover:bg-gray-100 hover:text-gold transition-colors">💬 Comment</button>
                    <button class="flex-1 py-1.5 rounded-md text-[13px] font-semibold text-[#65676b] hover:bg-gray-100 hover:text-gold transition-colors">↗ Share</button>
                </div>
            </div>

            <div class="bg-white rounded-[10px] border border-gray-200 overflow-hidden flex flex-col shadow-sm hover:shadow-lg transition-shadow duration-300">
                <div class="flex items-center gap-3 px-3.5 py-3">
                    <div class="w-[38px] h-[38px] rounded-full flex items-center justify-center text-white text-[13px] font-bold shrink-0" style="background-color: #d86c00">MR</div>
                    <div class="flex-1">
                        <div class="font-bold text-[#050505] text-sm leading-tight">Movement Rx (MRx)</div>
                        <div class="text-xs text-[#65676b] mt-0.5">May 11 &middot; 🌐</div>
                    </div>
                </div>
                <img class="w-full aspect-square object-cover" src="assets/organic-9.png" alt="Post">
                <div class="px-3.5 py-3 text-[13px] text-[#050505] leading-snug flex-1">
                    Be Well to Lead Well — an immersive, freeing weekend to help you take back control of your time. May 16–19, 2024.
                    <span class="block text-gold mt-1 text-xs">#BeWellLeadWell #Retreat #MRx</span>
                </div>
                <div class="px-3.5 py-2.5 flex justify-between items-center border-t border-gray-100 text-xs text-[#65676b]">
                    <div class="flex items-center gap-1.5">
                        <div class="flex items-center"><div class="w-[18px] h-[18px] rounded-full bg-[#1877f2] border-2 border-white flex items-center justify-center text-[9px] relative z-10 -ml-1 first:ml-0">👍</div><div class="w-[18px] h-[18px] rounded-full bg-[#f33e58] border-2 border-white flex items-center justify-center text-[9px] relative z-10 -ml-1 first:ml-0">❤️</div><div class="w-[18px] h-[18px] rounded-full bg-[#f7b928] border-2 border-white flex items-center justify-center text-[9px] relative z-10 -ml-1 first:ml-0">😮</div></div>
                        <span>231</span>
                    </div>
                    <span>36 comments &middot; 69 shares</span>
                </div>
                <div class="px-2 py-2 flex items-center justify-between border-t border-gray-100">
                    <button class="flex-1 py-1.5 rounded-md text-[13px] font-semibold text-[#65676b] hover:bg-gray-100 hover:text-gold transition-colors">👍 Like</button>
                    <button class="flex-1 py-1.5 rounded-md text-[13px] font-semibold text-[#65676b] hover:bg-gray-100 hover:text-gold transition-colors">💬 Comment</button>
                    <button class="flex-1 py-1.5 rounded-md text-[13px] font-semibold text-[#65676b] hover:bg-gray-100 hover:text-gold transition-colors">↗ Share</button>
                </div>
            </div>

            <div class="bg-white rounded-[10px] border border-gray-200 overflow-hidden flex flex-col shadow-sm hover:shadow-lg transition-shadow duration-300">
                <div class="flex items-center gap-3 px-3.5 py-3">
                    <div class="w-[38px] h-[38px] rounded-full flex items-center justify-center text-white text-[13px] font-bold shrink-0" style="background-color: #8B6914">CT</div>
                    <div class="flex-1">
                        <div class="font-bold text-[#050505] text-sm leading-tight">CT Impact</div>
                        <div class="text-xs text-[#65676b] mt-0.5">Apr 20 &middot; 🌐</div>
                    </div>
                </div>
                <img class="w-full aspect-square object-cover" src="assets/organic-10.png" alt="Post">
                <div class="px-3.5 py-3 text-[13px] text-[#050505] leading-snug flex-1">
                    Business Strategist: Business in a Box with Jacob Clendenning. Friday, April 26 | Starts at 10:00 AM. Register now!
                    <span class="block text-gold mt-1 text-xs">#BusinessStrategist #CTImpact #Webinar</span>
                </div>
                <div class="px-3.5 py-2.5 flex justify-between items-center border-t border-gray-100 text-xs text-[#65676b]">
                    <div class="flex items-center gap-1.5">
                        <div class="flex items-center"><div class="w-[18px] h-[18px] rounded-full bg-[#1877f2] border-2 border-white flex items-center justify-center text-[9px] relative z-10 -ml-1 first:ml-0">👍</div><div class="w-[18px] h-[18px] rounded-full bg-[#f33e58] border-2 border-white flex items-center justify-center text-[9px] relative z-10 -ml-1 first:ml-0">❤️</div></div>
                        <span>198</span>
                    </div>
                    <span>31 comments &middot; 58 shares</span>
                </div>
                <div class="px-2 py-2 flex items-center justify-between border-t border-gray-100">
                    <button class="flex-1 py-1.5 rounded-md text-[13px] font-semibold text-[#65676b] hover:bg-gray-100 hover:text-gold transition-colors">👍 Like</button>
                    <button class="flex-1 py-1.5 rounded-md text-[13px] font-semibold text-[#65676b] hover:bg-gray-100 hover:text-gold transition-colors">💬 Comment</button>
                    <button class="flex-1 py-1.5 rounded-md text-[13px] font-semibold text-[#65676b] hover:bg-gray-100 hover:text-gold transition-colors">↗ Share</button>
                </div>
            </div>

            <div class="bg-white rounded-[10px] border border-gray-200 overflow-hidden flex flex-col shadow-sm hover:shadow-lg transition-shadow duration-300">
                <div class="flex items-center gap-3 px-3.5 py-3">
                    <div class="w-[38px] h-[38px] rounded-full flex items-center justify-center text-white text-[13px] font-bold shrink-0" style="background-color: #2d5a2d">TD</div>
                    <div class="flex-1">
                        <div class="font-bold text-[#050505] text-sm leading-tight">CT Impact · Total Disruption</div>
                        <div class="text-xs text-[#65676b] mt-0.5">Aug 1 &middot; 🌐</div>
                    </div>
                </div>
                <img class="w-full aspect-square object-cover" src="assets/organic-11.png" alt="Post">
                <div class="px-3.5 py-3 text-[13px] text-[#050505] leading-snug flex-1">
                    Total Disruption Conference — August 10. A dynamic dialogue challenging the status quo. Jacob Clendenning & Michael Libercci.
                    <span class="block text-gold mt-1 text-xs">#TotalDisruption #BusinessConference #CTImpact</span>
                </div>
                <div class="px-3.5 py-2.5 flex justify-between items-center border-t border-gray-100 text-xs text-[#65676b]">
                    <div class="flex items-center gap-1.5">
                        <div class="flex items-center"><div class="w-[18px] h-[18px] rounded-full bg-[#1877f2] border-2 border-white flex items-center justify-center text-[9px] relative z-10 -ml-1 first:ml-0">👍</div><div class="w-[18px] h-[18px] rounded-full bg-[#f33e58] border-2 border-white flex items-center justify-center text-[9px] relative z-10 -ml-1 first:ml-0">❤️</div><div class="w-[18px] h-[18px] rounded-full bg-[#f7b928] border-2 border-white flex items-center justify-center text-[9px] relative z-10 -ml-1 first:ml-0">🔥</div></div>
                        <span>534</span>
                    </div>
                    <span>96 comments &middot; 201 shares</span>
                </div>
                <div class="px-2 py-2 flex items-center justify-between border-t border-gray-100">
                    <button class="flex-1 py-1.5 rounded-md text-[13px] font-semibold text-[#65676b] hover:bg-gray-100 hover:text-gold transition-colors">👍 Like</button>
                    <button class="flex-1 py-1.5 rounded-md text-[13px] font-semibold text-[#65676b] hover:bg-gray-100 hover:text-gold transition-colors">💬 Comment</button>
                    <button class="flex-1 py-1.5 rounded-md text-[13px] font-semibold text-[#65676b] hover:bg-gray-100 hover:text-gold transition-colors">↗ Share</button>
                </div>
            </div>

            <div class="bg-white rounded-[10px] border border-gray-200 overflow-hidden flex flex-col shadow-sm hover:shadow-lg transition-shadow duration-300">
                <div class="flex items-center gap-3 px-3.5 py-3">
                    <div class="w-[38px] h-[38px] rounded-full flex items-center justify-center text-white text-[13px] font-bold shrink-0" style="background-color: #2d5a2d">TD</div>
                    <div class="flex-1">
                        <div class="font-bold text-[#050505] text-sm leading-tight">CT Impact · Total Disruption</div>
                        <div class="text-xs text-[#65676b] mt-0.5">Aug 2 &middot; 🌐</div>
                    </div>
                </div>
                <img class="w-full aspect-square object-cover" src="assets/organic-12.png" alt="Post">
                <div class="px-3.5 py-3 text-[13px] text-[#050505] leading-snug flex-1">
                    Total Disruption Conference 2024 — August 10. Expert Speakers, Business Insights & Networking Opportunities.
                    <span class="block text-gold mt-1 text-xs">#TotalDisruption2024 #Networking #CTImpact</span>
                </div>
                <div class="px-3.5 py-2.5 flex justify-between items-center border-t border-gray-100 text-xs text-[#65676b]">
                    <div class="flex items-center gap-1.5">
                        <div class="flex items-center"><div class="w-[18px] h-[18px] rounded-full bg-[#1877f2] border-2 border-white flex items-center justify-center text-[9px] relative z-10 -ml-1 first:ml-0">👍</div><div class="w-[18px] h-[18px] rounded-full bg-[#f33e58] border-2 border-white flex items-center justify-center text-[9px] relative z-10 -ml-1 first:ml-0">❤️</div></div>
                        <span>489</span>
                    </div>
                    <span>82 comments &middot; 175 shares</span>
                </div>
                <div class="px-2 py-2 flex items-center justify-between border-t border-gray-100">
                    <button class="flex-1 py-1.5 rounded-md text-[13px] font-semibold text-[#65676b] hover:bg-gray-100 hover:text-gold transition-colors">👍 Like</button>
                    <button class="flex-1 py-1.5 rounded-md text-[13px] font-semibold text-[#65676b] hover:bg-gray-100 hover:text-gold transition-colors">💬 Comment</button>
                    <button class="flex-1 py-1.5 rounded-md text-[13px] font-semibold text-[#65676b] hover:bg-gray-100 hover:text-gold transition-colors">↗ Share</button>
                </div>
            </div>

        </div>
        </div>
        
        <div id="viewAllBtnWrapper" class="mt-12 mb-12 text-center animate-fade-in relative z-10" style="animation-delay: 0.5s">
            <button id="viewAllBtn" class="btn-gold inline-flex items-center justify-center min-w-[200px] text-sm font-bold tracking-[0.2em] uppercase px-12 py-5 shadow-lg border border-transparent hover:border-charcoal/10 rounded-sm">
                View All
            </button>
        </div>
"""

js_html = """
    <script>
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
"""

with open('organic.html', 'r', encoding='utf-8') as f:
    text = f.read()

# Insert gallery_html before </main>
text = text.replace('</main>', gallery_html + '\n    </main>')

# Insert JS before </body>
text = text.replace('</body>', js_html + '\n</body>')

with open('organic.html', 'w', encoding='utf-8') as f:
    f.write(text)

print("Restored 12-post grid fully.")
