import re
import os

filepath = 'templates/dashboard.html'
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

# Extract CSS
css_match = re.search(r'<style>(.*?)</style>', content, re.DOTALL)
css = css_match.group(1).strip() if css_match else "CSS not found"

# Extract JS
js_match = re.search(r'<script>(.*?)</script>', content, re.DOTALL)
js = js_match.group(1).strip() if js_match else "JS not found"

# Extract HTML (everything except CSS and JS inside tags)
html = re.sub(r'<style>.*?</style>', '<link rel="stylesheet" href="dashboard.css">', content, flags=re.DOTALL)
html = re.sub(r'<script>.*?</script>', '<script src="dashboard.js"></script>', html, flags=re.DOTALL)

with open('dashboard_code_parts.md', 'w', encoding='utf-8') as f:
    f.write("# Dashboard Code (Split into 3 Parts)\n\n")
    f.write("## Part 1: CSS (Styles)\n```css\n" + css + "\n```\n\n")
    f.write("## Part 2: HTML (Structure)\n```html\n" + html + "\n```\n\n")
    f.write("## Part 3: JavaScript (Logic)\n```javascript\n" + js + "\n```\n")

print("Successfully created dashboard_code_parts.md")
