import os
import glob
import re
from datetime import datetime, timedelta

# 1. Update robots meta tag in quote-of-the-day HTML files
qotd_files = sorted(glob.glob('quote-of-the-day/2026-*.html'))
today_dt = datetime.now()
today_str = today_dt.strftime("%Y-%m-%d")
window_start_dt = today_dt - timedelta(days=29)

BLOCKLIST_PATTERNS = [
    r'\bfuck\w*\b',
    r'\bshitt?\w*\b',
    r'\bbitch\w*\b',
    r'\bsuicid\w*\b',
    r'\bkill yourself\b',
]

def is_clean_qotd(html_content):
    bq = re.findall(r'<blockquote[^>]*>(.*?)</blockquote>', html_content, re.S)
    text = " ".join(bq).lower()
    return not any(re.search(pat, text) for pat in BLOCKLIST_PATTERNS)

updated_noindex = 0
updated_index = 0
clean_indexed_files = set()

for file_path in qotd_files:
    fname = os.path.basename(file_path)
    date_str = fname.replace('.html', '')
    try:
        page_dt = datetime.strptime(date_str, "%Y-%m-%d")
    except ValueError:
        continue

    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()

    # Keep last 30 active days (up to today) as indexable ONLY if clean
    if window_start_dt.date() <= page_dt.date() <= today_dt.date() and is_clean_qotd(content):
        robots_directive = '<meta name="robots" content="index, follow">'
        updated_index += 1
        clean_indexed_files.add(fname)
    else:
        robots_directive = '<meta name="robots" content="noindex, follow">'
        updated_noindex += 1

    if re.search(r'<meta\s+name=["\']robots["\'][^>]*>', content, re.IGNORECASE):
        new_content = re.sub(r'<meta\s+name=["\']robots["\'][^>]*>', robots_directive, content, flags=re.IGNORECASE)
    else:
        if '<meta name="viewport"' in content:
            new_content = content.replace(
                '<meta name="viewport" content="width=device-width, initial-scale=1.0">',
                f'<meta name="viewport" content="width=device-width, initial-scale=1.0">\n  {robots_directive}'
            )
        else:
            new_content = content.replace('<head>', f'<head>\n  {robots_directive}')

    if new_content != content:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(new_content)

print(f"QOTD meta robots updated (today={today_str}): {updated_index} clean pages indexed, {updated_noindex} archive/future/filtered pages set to noindex, follow.")

# 2. Build Clean, High-Value sitemap.xml
urls = []

# Core Root Pages
urls.append(('https://quotebook.me/', today_str, 'daily', '1.0'))
urls.append(('https://quotebook.me/quotes.html', today_str, 'daily', '0.9'))
urls.append(('https://quotebook.me/quotes/', today_str, 'weekly', '0.9'))
urls.append(('https://quotebook.me/authors/', today_str, 'weekly', '0.9'))
urls.append(('https://quotebook.me/quotes/popular-quotes.html', today_str, 'weekly', '0.9'))
urls.append(('https://quotebook.me/quotes/gandhi-jayanti-quotes.html', today_str, 'weekly', '0.85'))
urls.append(('https://quotebook.me/poster.html', today_str, 'weekly', '0.85'))
urls.append(('https://quotebook.me/blog/', today_str, 'weekly', '0.8'))
urls.append(('https://quotebook.me/blog/attitude-status-captions.html', today_str, 'weekly', '0.8'))
urls.append(('https://quotebook.me/quote-of-the-day/', today_str, 'daily', '0.8'))
urls.append(('https://quotebook.me/gallery/', today_str, 'monthly', '0.7'))
urls.append(('https://quotebook.me/about.html', today_str, 'monthly', '0.5'))
urls.append(('https://quotebook.me/contact.html', today_str, 'monthly', '0.5'))
urls.append(('https://quotebook.me/terms.html', today_str, 'monthly', '0.4'))
urls.append(('https://quotebook.me/privacy.html', today_str, 'monthly', '0.4'))

# All Author Pages
author_files = sorted(glob.glob('authors/*.html'))
for af in author_files:
    bf = os.path.basename(af)
    if bf == 'index.html':
        continue
    urls.append((f'https://quotebook.me/authors/{bf}', today_str, 'monthly', '0.7'))

# All Category Collection Pages under quotes/
quote_files = sorted(glob.glob('quotes/**/*.html', recursive=True))
for qf in quote_files:
    rel = os.path.relpath(qf, 'quotes').replace('\\', '/')
    if rel in ['index.html', 'popular-quotes.html', 'gandhi-jayanti-quotes.html']:
        continue
    urls.append((f'https://quotebook.me/quotes/{rel}', today_str, 'monthly', '0.7'))

# Only Clean Recent 30 Daily Quote Pages
for file_path in qotd_files:
    fname = os.path.basename(file_path)
    if fname in clean_indexed_files:
        date_str = fname.replace('.html', '')
        urls.append((f'https://quotebook.me/quote-of-the-day/{fname}', date_str, 'monthly', '0.6'))

xml_entries = []
for loc, lastmod, freq, prio in urls:
    xml_entries.append(f'''  <url>
    <loc>{loc}</loc>
    <lastmod>{lastmod}</lastmod>
    <changefreq>{freq}</changefreq>
    <priority>{prio}</priority>
  </url>''')

sitemap_content = '''<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
''' + "\n".join(xml_entries) + '\n</urlset>\n'

with open('sitemap.xml', 'w', encoding='utf-8') as f:
    f.write(sitemap_content)

print(f"Generated clean sitemap.xml with {len(urls)} curated, indexable URLs!")
