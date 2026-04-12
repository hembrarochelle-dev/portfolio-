import re

with open('contact.html', 'r', encoding='utf-8') as f:
    contact_html = f.read()

# Extract from <html> to end of <nav>
head_nav_match = re.search(r'(<!DOCTYPE html>.*?</nav>)', contact_html, re.DOTALL)
head_nav = head_nav_match.group(1)

# Extract <footer> to </html>
footer_match = re.search(r'(<footer.*</html>)', contact_html, re.DOTALL)
footer = footer_match.group(1)

# Modify head elements
head_nav = head_nav.replace('<title>Contact | Marketing & SEO Associate</title>', '<title>Organic Posts | Marketing & SEO Associate</title>')
head_nav = head_nav.replace('body class="bg-off-white', 'body class="bg-[#f0f2f5]')

posts = [
    {"icon": "CT", "bg": "#8B6914", "name": "CT Impact", "time": "Sponsored", "img": "organic-1.png", "caption": "Come Join Us — Strategic Synergy: Transformative Coaching for Business Titans. Monday, Feb 26 | 11 AM MT", "tags": "#StrategicSynergy #BusinessCoaching #CTImpact", "stats": "247", "reacts": "👍❤️", "extras": "38 comments &middot; 91 shares"},
    {"icon": "CT", "bg": "#8B6914", "name": "CT Impact", "time": "2d", "img": "organic-2.png", "caption": "Upcoming FREE Webinar — Feb 26. Cultivate leadership skills, foster strategic thinking, and drive impactful change!", "tags": "#FreeWebinar #Leadership #CTImpact", "stats": "183", "reacts": "👍❤️😮", "extras": "24 comments &middot; 62 shares"},
    {"icon": "CB", "bg": "#d93025", "name": "Cyberbacker Alaska", "time": "Dec 24", "img": "organic-3.png", "caption": "Wishing you a Merry Christmas filled with joy and wonder. Thank you for your continued partnership and support!", "tags": "#HappyHolidays #Cyberbacker", "stats": "312", "reacts": "❤️👍", "extras": "57 comments &middot; 28 shares"},
    {"icon": "CT", "bg": "#8B6914", "name": "CT Impact", "time": "Mar 18", "img": "organic-4.png", "caption": "Message to Mission Summit — FREE 14-Day Online Summit. Turn your heartfelt message into a powerful mission! March 18–31.", "tags": "#MessageToMission #OnlineSummit", "stats": "421", "reacts": "👍❤️😮", "extras": "74 comments &middot; 153 shares"},
    {"icon": "CT", "bg": "#8B6914", "name": "CT Impact", "time": "Mar 19", "img": "organic-5.png", "caption": "March 21 Speakers — Jake Clendenning & Courtney Kaplan at the FREE Message to Mission Online Speaker Summit!", "tags": "#MessageToMission #Speakers #CTImpact", "stats": "198", "reacts": "👍❤️", "extras": "31 comments &middot; 77 shares"},
    {"icon": "CT", "bg": "#8B6914", "name": "CT Impact", "time": "Mar 20", "img": "organic-6.png", "caption": "The FREE Message to Mission Summit runs March 18–31. Join us on a transformative journey — turn your message into a mission!", "tags": "#MessageToMission #FreeEvent #CTImpact", "stats": "265", "reacts": "👍❤️", "extras": "45 comments &middot; 102 shares"},
    {"icon": "CT", "bg": "#8B6914", "name": "CT Impact", "time": "4d", "img": "organic-7.png", "caption": "Follow us on Social Media! Stay updated on all our events and exchange messages with us. Links in caption!", "tags": "#CTImpact #SocialMedia #Leadership", "stats": "156", "reacts": "👍❤️", "extras": "19 comments &middot; 44 shares"},
    {"icon": "MR", "bg": "#d86c00", "name": "Movement Rx (MRx)", "time": "May 10", "img": "organic-8.png", "caption": "Be Well, Lead Well — 4-Day Retreat outside Colorado Springs. May 16–19, 2024. Avail it for $400!", "tags": "#BeWellLeadWell #LeadershipRetreat #MRx", "stats": "289", "reacts": "👍❤️", "extras": "43 comments &middot; 87 shares"},
    {"icon": "MR", "bg": "#d86c00", "name": "Movement Rx (MRx)", "time": "May 11", "img": "organic-9.png", "caption": "Be Well to Lead Well — an immersive, freeing weekend to help you take back control of your time. May 16–19, 2024.", "tags": "#BeWellLeadWell #Retreat #MRx", "stats": "231", "reacts": "👍❤️😮", "extras": "36 comments &middot; 69 shares"},
    {"icon": "CT", "bg": "#8B6914", "name": "CT Impact", "time": "Apr 20", "img": "organic-10.png", "caption": "Business Strategist: Business in a Box with Jacob Clendenning. Friday, April 26 | Starts at 10:00 AM. Register now!", "tags": "#BusinessStrategist #CTImpact #Webinar", "stats": "198", "reacts": "👍❤️", "extras": "31 comments &middot; 58 shares"},
    {"icon": "TD", "bg": "#2d5a2d", "name": "CT Impact · Total Disruption", "time": "Aug 1", "img": "organic-11.png", "caption": "Total Disruption Conference — August 10. A dynamic dialogue challenging the status quo. Jacob Clendenning & Michael Libercci.", "tags": "#TotalDisruption #BusinessConference #CTImpact", "stats": "534", "reacts": "👍❤️🔥", "extras": "96 comments &middot; 201 shares"},
    {"icon": "TD", "bg": "#2d5a2d", "name": "CT Impact · Total Disruption", "time": "Aug 2", "img": "organic-12.png", "caption": "Total Disruption Conference 2024 — August 10. Expert Speakers, Business Insights & Networking Opportunities.", "tags": "#TotalDisruption2024 #Networking #CTImpact", "stats": "489", "reacts": "👍❤️��", "extras": "82 comments &middot; 175 shares"}
]

content = """
    <main class="pt-32 pb-24 px-4 sm:px-6">
        <div class="text-center mb-12 animate-fade-in">
            <h1 class="text-4xl sm:text-5xl font-bold text-gray-900 mb-3 font-serif">Organic Posts</h1>
            <p class="text-gray-500 font-light text-[15px]">A scroll-stopping social media design</p>
        </div>
        
        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6 max-w-6xl mx-auto animate-slide-up" style="animation-delay: 0.2s">
"""

for p in posts:
    # generate reaction icons html
    react_html = ""
    for r in ["👍", "❤️", "😮", "🔥"]:
        if r in p["reacts"]:
            bg_col = "#1877f2" if r == "👍" else ("#f33e58" if r == "❤️" else "#f7b928")
            react_html += f'<div class="w-[18px] h-[18px] rounded-full { "bg-[" + bg_col + "]" } border-2 border-white flex items-center justify-center text-[9px] relative z-10 -ml-1 first:ml-0">{r}</div>'

    content += f"""
            <div class="bg-white rounded-[10px] border border-gray-200 overflow-hidden flex flex-col shadow-sm hover:shadow-lg transition-shadow duration-300">
                <div class="flex items-center gap-3 px-3.5 py-3">
                    <div class="w-[38px] h-[38px] rounded-full flex items-center justify-center text-white text-[13px] font-bold shrink-0" style="background-color: {p['bg']}">{p['icon']}</div>
                    <div class="flex-1">
                        <div class="font-bold text-[#050505] text-sm leading-tight">{p['name']}</div>
                        <div class="text-xs text-[#65676b] mt-0.5">{p['time']} &middot; 🌐</div>
                    </div>
                </div>
                <img class="w-full aspect-square object-cover" src="assets/{p['img']}" alt="Post">
                <div class="px-3.5 py-3 text-[13px] text-[#050505] leading-snug flex-1">
                    {p['caption']}
                    <span class="block text-[#1877f2] mt-1 text-xs">{p['tags']}</span>
                </div>
                <div class="px-3.5 py-2.5 flex justify-between items-center border-t border-gray-100 text-xs text-[#65676b]">
                    <div class="flex items-center gap-1.5">
                        <div class="flex items-center">{react_html}</div>
                        <span>{p['stats']}</span>
                    </div>
                    <span>{p['extras']}</span>
                </div>
                <div class="px-2 py-2 flex items-center justify-between border-t border-gray-100">
                    <button class="flex-1 py-1.5 rounded-md text-[13px] font-semibold text-[#65676b] hover:bg-gray-100 hover:text-[#1877f2] transition-colors">👍 Like</button>
                    <button class="flex-1 py-1.5 rounded-md text-[13px] font-semibold text-[#65676b] hover:bg-gray-100 hover:text-[#1877f2] transition-colors">💬 Comment</button>
                    <button class="flex-1 py-1.5 rounded-md text-[13px] font-semibold text-[#65676b] hover:bg-gray-100 hover:text-[#1877f2] transition-colors">↗ Share</button>
                </div>
            </div>
"""

content += """
        </div>
        
        <div class="mt-20 text-center animate-fade-in" style="animation-delay: 0.5s">
            <a href="https://www.facebook.com/ctimpact" target="_blank" class="inline-flex items-center gap-2 bg-[#1877f2] hover:bg-[#166fe5] text-white text-[15px] font-bold px-10 py-4 shadow-lg hover:shadow-xl transition-all rounded-[8px]">
                <svg width="18" height="18" viewBox="0 0 24 24" fill="#fff"><path d="M24 12.073C24 5.405 18.627 0 12 0S0 5.405 0 12.073C0 18.1 4.388 23.094 10.125 24v-8.437H7.078v-3.49h3.047V9.41c0-3.025 1.792-4.697 4.533-4.697 1.312 0 2.686.236 2.686.236v2.97h-1.514c-1.491 0-1.956.93-1.956 1.886v2.267h3.328l-.532 3.49h-2.796V24C19.612 23.094 24 18.1 24 12.073z"/></svg>
                Follow CT Impact on Facebook
            </a>
        </div>
    </main>
"""

with open('organic.html', 'w', encoding='utf-8') as f:
    f.write(head_nav + content + footer)
