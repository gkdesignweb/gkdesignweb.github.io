#!/usr/bin/env python3
"""Build the static site from the Design-canvas artboard.

    python3 src/build.py          (run from the repository root)

Reads src/project/Main.dc.html -- the design source, the same artboard the
Claude artifact holds -- and writes index.html, assets/site.css, assets/app.js,
robots.txt and sitemap.xml into the repository root.

THOSE OUTPUTS ARE GENERATED. Edit the artboard, or this script, and rebuild;
hand edits to index.html or assets/site.css are lost on the next build.

Images under assets/ are NOT generated. They are referenced by the BLOB map
below, which maps each artboard blob id to a file that must already be there.
"""
import io, os, re, json, subprocess, tempfile

SRC  = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(SRC)
SITE_URL = 'https://gkdesignweb.github.io/'

def wr(p, s):
    io.open(os.path.join(ROOT, p), 'w', encoding='utf-8').write(s)
    return len(s)

def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')

# ---------------------------------------------------------------- source
# The artboard is a single file; its three parts come out by position, the
# same way every edit script in this project has cut them.
_board = io.open(os.path.join(SRC, 'project', 'Main.dc.html'), encoding='utf-8').read()
css    = re.search(r'<style>(.*?)</style>', _board, re.S).group(1)
markup = _board.split('</helmet>', 1)[1].split('</x-dc>', 1)[0]
logic  = _board.split('data-dc-script', 1)[1].split('>', 1)[1].rsplit('</script>', 1)[0]

# ---------------------------------------------------------------- projects
i = logic.index('get projects()')
j = logic.index('[', logic.index('return', i))
depth = 0
for k in range(j, len(logic)):
    if logic[k] == '[':
        depth += 1
    elif logic[k] == ']':
        depth -= 1
        if depth == 0:
            end = k + 1
            break
_pjs = os.path.join(tempfile.gettempdir(), '_gk_projects.js')
io.open(_pjs, 'w', encoding='utf-8').write(
    'const P=%s;process.stdout.write(JSON.stringify(P));' % logic[j:end])
projects = json.loads(subprocess.check_output(['node', _pjs]))
os.remove(_pjs)
assert len(projects) == 5, 'expected 5 projects, got %d' % len(projects)

# ---------------------------------------------------------------- assets
BLOB = {
    'f72236d600ab7733132733a42dd014e0': 'figure-body.png',
    'a8b093bd7479390565bfd4c16e087aab': 'figure-head.png',
    '74d5a0d562d11dffb1892df868302cea': 'figure-eyes.png',
    'e0548ceecb11f9fbfb6903f7912ea8a9': 'figure-hand.png',
    'ebdd949be8985ccd2fa2b50df41fb3df': 'xp-1-studio.jpg',
    '408a062cd984d190c7fcd20447527a2e': 'xp-2-enterprise.jpg',
    '7e5d6ed91a58c2b4ac005a18692dd9ed': 'xp-3-product.jpg',
    '15cfc654b1968647eb04049fca6d675f': 'xp-4-cafe.jpg',
    '4cc368bbd09108d2c023da5993d05271': 'xp-5-magazine.jpg',
    'eae75e3e666ff49408eb2035b117f662': 'case1-a.jpg',
    'd5603728ac224fd55daaf347b5a0cb89': 'case1-b.jpg',
    '5f66c57dc17efd615553bcfcce33f8a1': 'case2-a.jpg',
    'cc331ddd507060922695ab006af273ca': 'case2-b.jpg',
    '3127bc7a7c8cc2eae91a09e88f87db5d': 'case3-a.jpg',
    '3a513575982b643476e8635a07f46b6c': 'case3-b.jpg',   # replaced (was watermarked)
    '0239c8a0c53423078ade50125d21c6c8': 'case4-a.jpg',   # replaced (was watermarked)
    '319cb0345c7136fec648a48afb0c4852': 'case4-b.jpg',
    'c8c5f06750a280e2c4699f90382a7047': 'case5-a.jpg',
    '1577adfb14f3d284c99ccdde521d3740': 'case5-b.jpg',
    'a6979ca08c7a5a49896389f5389c712f': 'studio.jpg',
    '9686205de5645b97dab22991b6aaa6bb': 'ecosaver-brand.jpg',
}
used = sorted(set(re.findall(r'/_blob/([0-9a-f]{32})', markup + logic)))
unmapped = [b for b in used if b not in BLOB]
assert not unmapped, 'unmapped blobs: %s' % unmapped
for name in set(BLOB.values()):
    assert os.path.exists(os.path.join(ROOT, 'assets', name)), 'missing asset ' + name

deblob = lambda s: re.sub(r'/_blob/([0-9a-f]{32})',
                          lambda m: 'assets/' + BLOB[m.group(1)], s)

# both frames carry a different photo from the original artboard, so their alt text follows the new subject
projects[2]['alt2'] = 'A forklift parked in an aisle between tall pallet racking in a warehouse'
projects[3]['alt']  = ('A colour swatch book, paper colour chips and an iPad showing palette '
                       'sketches laid out on a designer\u2019s desk')
for p in projects:
    p['img'], p['img2'] = deblob(p['img']), deblob(p['img2'])

# ---------------------------------------------------------------- expand the discipline list
m = re.search(r'<sc-for list="\{\{sectors\}\}"[^>]*>(.*?)</sc-for>', markup, re.S)
assert m, 'sectors loop not found'
tpl, blocks = m.group(1), []
for k, p in enumerate(projects):
    s = tpl
    for key in ('no', 'lineA', 'lineB', 'desc', 'cat', 'title', 'short', 'alt'):
        s = s.replace('{{s.%s}}' % key, esc(p[key]))
    for key in ('img', 'fill', 'on', 'ink'):
        s = s.replace('{{s.%s}}' % key, p[key])
    s = s.replace('{{s.dir}}', 'row' if k % 2 == 0 else 'row-reverse')
    s = s.replace('onClick="{{s.open}}"', 'type="button" data-case="%d"' % k)
    blocks.append(s)
markup = markup[:m.start()] + ''.join(blocks) + markup[m.end():]

# ---------------------------------------------------------------- drawer -> JS mount point
# the drawer is the last block and nests its own sc-if/sc-for, so close on the outermost tag
start = markup.index('<sc-if value="{{isOpen}}"')
stop = markup.rindex('</sc-if>') + len('</sc-if>')
assert markup.count('<sc-if') == 2, 'unexpected sc-if nesting'
markup = markup[:start] + '<div id="drawerMount"></div>' + markup[stop:]

# ---------------------------------------------------------------- in-page jumps become real anchors
markup = re.sub(r'<button onClick="\{\{nav\.top\}\}" class="ar" style="([^"]*)">GK</button>',
                r'<a href="#top" class="ar" aria-label="Back to top" style="\1">GK</a>', markup)
markup = re.sub(r'<button class="ico" onClick="\{\{nav\.contact\}\}" aria-label="([^"]*)">(.*?)</button>',
                lambda m: '<a class="ico" href="#contact" aria-label="%s">%s</a>' % (m.group(1), m.group(2)),
                markup, flags=re.S)
markup = re.sub(r'<button onClick="\{\{nav\.(\w+)\}\}">([^<]*)</button>',
                lambda m: '<a href="#%s">%s</a>' % (m.group(1), m.group(2)), markup)
markup = markup.replace('<button class="pill dark" onClick="{{copy}}">{{copyLabel}}</button>',
                        '<button class="pill dark" type="button" id="copyBtn">Contact me</button>')

markup = deblob(markup)
leftover = sorted(set(re.findall(r'\{\{[^}]*\}\}', markup)))
assert not leftover, 'unresolved holes: %s' % leftover
assert '<sc-' not in markup, 'directive left in markup'

# ---------------------------------------------------------------- css: anchors in the nav pill
css = css.replace('.navpill button', '.navpill button,.navpill a')
# in-page jumps are real anchors now, so scrolling is the browser's job
css += ('\n@media (prefers-reduced-motion:no-preference){html{scroll-behavior:smooth}}\n'
        'html{scroll-padding-top:96px}\n')

# ---------------------------------------------------------------- app.js
app = io.open(os.path.join(SRC, 'app_template.js'), encoding='utf-8').read().replace('/*__PROJECTS__*/', json.dumps(projects, ensure_ascii=False))

# ---------------------------------------------------------------- page
TITLE = 'Gerrard Kok \u2014 Supply Chain, Operations &amp; Digital Commerce'
DESC = ('Gerrard Kok is a supply chain and global operations professional based in '
        'Kuala Lumpur, Malaysia, working across sourcing, digital transformation, '
        'operations management, design and e-commerce.')
ld = {
    '@context': 'https://schema.org',
    '@type': 'Person',
    'name': 'Gerrard Kok',
    'url': SITE_URL,
    'email': 'mailto:kok_gerrard@hotmail.com',
    'jobTitle': 'Project & Digital Commerce Executive',
    'description': DESC,
    'address': {'@type': 'PostalAddress', 'addressLocality': 'Kuala Lumpur',
                'addressCountry': 'MY'},
    'worksFor': {'@type': 'Organization', 'name': 'Cranberry International'},
    'knowsAbout': ['Supply chain management', 'Strategic sourcing',
                   'Digital transformation', 'Operations management',
                   'Design and creative direction', 'E-commerce'],
    'sameAs': ['https://www.linkedin.com/in/gerrardkok/'],
}

html = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>%(title)s</title>
<meta name="description" content="%(desc)s">
<link rel="canonical" href="%(url)s">
<meta name="author" content="Gerrard Kok">
<meta name="theme-color" content="#F4F3F0">
<meta property="og:type" content="profile">
<meta property="og:title" content="%(title)s">
<meta property="og:description" content="%(desc)s">
<meta property="og:url" content="%(url)s">
<meta property="og:image" content="%(url)sassets/og.jpg">
<meta property="og:locale" content="en_MY">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="%(title)s">
<meta name="twitter:description" content="%(desc)s">
<meta name="twitter:image" content="%(url)sassets/og.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;600;800&amp;family=Inter:wght@400;500&amp;family=JetBrains+Mono:wght@400&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/site.css">
<script type="application/ld+json">%(ld)s</script>
</head>
<body>
%(body)s
<script src="assets/app.js" defer></script>
</body>
</html>
''' % {'title': TITLE, 'desc': esc(DESC), 'url': SITE_URL,
       'ld': json.dumps(ld, ensure_ascii=False), 'body': markup.strip()}

# src/ holds the design source and the build; it is served but not worth crawling
robots = ('User-agent: *\nAllow: /\nDisallow: /src/\n\n'
          'Sitemap: %ssitemap.xml\n') % SITE_URL
# lastmod tells Google when the page actually changed, so a recrawl is
# worth its while. Taken from the build, not hardcoded.
_lastmod = __import__('datetime').date.today().isoformat()
sitemap = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
           '  <url>\n    <loc>%s</loc>\n    <lastmod>%s</lastmod>\n'
           '    <changefreq>monthly</changefreq>\n'
           '    <priority>1.0</priority>\n  </url>\n</urlset>\n') % (SITE_URL, _lastmod)

print('index.html   %6d bytes' % wr('index.html', html))
print('site.css     %6d bytes' % wr('assets/site.css', css.strip() + '\n'))
print('app.js       %6d bytes' % wr('assets/app.js', app))
print('robots.txt   %6d bytes' % wr('robots.txt', robots))
print('sitemap.xml  %6d bytes' % wr('sitemap.xml', sitemap))
# Google Search Console verification. Google re-checks this file
# periodically, so it has to keep being served; emitting it from the build
# means a clean rebuild cannot silently drop it and un-verify the property.
GSC_VERIFY = 'google37d794bbc1bf5ffc.html'
print('%-12s %6d bytes' % (GSC_VERIFY, wr(GSC_VERIFY, 'google-site-verification: %s\n' % GSC_VERIFY)))
wr('.nojekyll', '')
print('\nblobs used %d, all mapped; 5 cases expanded inline' % len(used))
