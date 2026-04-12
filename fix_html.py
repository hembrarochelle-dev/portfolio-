import re

with open('organic.html', 'r', encoding='utf-8') as f:
    html = f.read()

# I want to find where the 9 reels grid ends.
# It ends exactly where the 9th iframe is, followed by `</div>\n                </div>\n            </div>`
end_of_reels_pattern = re.compile(r'(<iframe src="https://www\.facebook\.com/plugins/video\.php\?height=476&href=https%3A%2F%2Fwww\.facebook\.com%2Freel%2F1239078711698661%2F.*?</iframe>\s*</div>\s*</div>\s*</div>\s*</div>)')

match_reels = end_of_reels_pattern.search(html)
if match_reels:
    reels_end_pos = match_reels.end(1)
    
    # Now find the </main> tag to keep the footer intact
    match_main = html.find('</main>', reels_end_pos)
    if match_main != -1:
        # Keep everything up to the end of the 9 reels grid, then add </main> and the rest of the file
        html = html[:reels_end_pos] + '\n    </main>\n' + html[match_main+len('</main>'):]
        
        with open('organic.html', 'w', encoding='utf-8') as f:
            f.write(html)
        print("Fixed HTML bounds.")
    else:
        print("Error: Could not find </main> tag.")
else:
    print("Error: Could not find end of 9th reel.")
    # let's print 1000 chars to debug
    print(html[-1000:])
