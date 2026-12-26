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
import io, os, re, json, subprocess, tempfile, hashlib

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
    # bottom layer, always sits on the flat page ground, so it needs no alpha:
    # flattened onto #F4F3F0 and shipped as JPEG, 831 KB -> 161 KB. The head,
    # eyes and hand stay PNG; they overlay this and animate.
    'f72236d600ab7733132733a42dd014e0': 'figure-body.jpg',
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

# ---------------------------------------------------------------- share card -> static markup
# The card is fixed content, so unlike the drawer it does not need rendering
# at runtime: the sc-if wrapper comes off, the handlers become ids, and the
# whole thing ships in the page hidden. It is handled BEFORE the drawer
# because the drawer block is found with rindex('</sc-if>'), which the card
# would otherwise be the last match for.
cs = markup.index('<sc-if value="{{cardOn}}"')
ce = markup.rindex('</sc-if>') + len('</sc-if>')
card = markup[cs:ce]
assert card.count('<sc-if') == 1, 'unexpected nesting in the share card'
card = card[card.index('>', card.index('<sc-if')) + 1:card.rindex('</sc-if>')]
for a, b in (
        ('class="cardFrame {{flipClass}}"', 'class="cardFrame" id="shareCard"'),
        (' ref="{{cardRef}}" onKeyDown="{{cardKey}}"', ''),
        ('onClick="{{closeCard}}"', 'type="button" data-cardclose="1"'),
        ('onClick="{{flipCard}}"', 'type="button" data-cardflip="1"'),
        ('onClick="{{share}}"', 'type="button" id="cardShare"'),
        ('{{shareLabel}}', 'Share'),
        # The top bar's copy button is replaced further down by a global
        # replace of this exact string, so the card's copy of it has to be
        # given its own id here or the two would share one.
        ('<button class="pill dark" onClick="{{copy}}">{{copyLabel}}</button>',
         '<button class="pill dark" type="button" id="cardCopy">Contact me</button>')):
    assert a in card, 'share card: %r not found' % a
    card = card.replace(a, b)
markup = markup[:cs] + '<div id="cardMount" hidden>' + card + '</div>' + markup[ce:]

# ---------------------------------------------------------------- drawer -> JS mount point
# the drawer is the last block and nests its own sc-if/sc-for, so close on the outermost tag
start = markup.index('<sc-if value="{{isOpen}}"')
stop = markup.rindex('</sc-if>') + len('</sc-if>')
assert markup.count('<sc-if') == 2, 'unexpected sc-if nesting'
markup = markup[:start] + '<div id="drawerMount"></div>' + markup[stop:]

# ---------------------------------------------------------------- in-page jumps become real anchors
markup = re.sub(r'<button onClick="\{\{nav\.top\}\}" class="ar" style="([^"]*)">GK</button>',
                r'<a href="#top" class="ar" aria-label="Back to top" style="\1">GK</a>', markup)
markup = re.sub(r'<button class="ico" onClick="\{\{openCard\}\}" (aria-haspopup="dialog" aria-label="[^"]*")>(.*?)</button>',
                lambda m: '<button class="ico" type="button" id="cardOpen" %s>%s</button>' % (m.group(1), m.group(2)),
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
DESC = ('Gerrard Kok \u2014 supply chain and global operations professional in '
        'Kuala Lumpur, Malaysia. Sourcing, digital transformation, operations, '
        'design, e-commerce.')
LASTMOD = __import__('datetime').date.today().isoformat()
OG_ALT = ('Gerrard Kok\u2019s name and disciplines beside a 3D illustration of him '
          'working at a laptop at a round table')

# A ProfilePage wrapping a Person is the shape Google documents for a profile,
# and the one answer engines reliably pick the entity out of. The @id values
# let the three nodes reference each other instead of repeating themselves.
PERSON_ID = SITE_URL + '#gerrard-kok'
SITE_ID = SITE_URL + '#website'
ld = {
    '@context': 'https://schema.org',
    '@graph': [
        {
            '@type': 'ProfilePage',
            '@id': SITE_URL,
            'url': SITE_URL,
            'name': 'Gerrard Kok',
            'inLanguage': 'en',
            'dateModified': LASTMOD,
            'isPartOf': {'@id': SITE_ID},
            'mainEntity': {'@id': PERSON_ID},
            'primaryImageOfPage': {'@id': SITE_URL + '#og'},
        },
        {
            '@type': 'WebSite',
            '@id': SITE_ID,
            'url': SITE_URL,
            'name': 'Gerrard Kok',
            'description': DESC,
            'inLanguage': 'en',
            'publisher': {'@id': PERSON_ID},
        },
        {
            '@type': 'ImageObject',
            '@id': SITE_URL + '#og',
            'url': SITE_URL + 'assets/og.jpg',
            'width': 1200,
            'height': 630,
            'caption': OG_ALT,
        },
        {
            '@type': 'Person',
            '@id': PERSON_ID,
            'name': 'Gerrard Kok',
            'givenName': 'Gerrard',
            'familyName': 'Kok',
            'url': SITE_URL,
            'mainEntityOfPage': {'@id': SITE_URL},
            'email': 'mailto:kok_gerrard@hotmail.com',
            'jobTitle': 'Project & Digital Commerce Executive',
            'description': DESC,
            'address': {'@type': 'PostalAddress', 'addressLocality': 'Kuala Lumpur',
                        'addressCountry': 'MY'},
            'worksFor': {'@type': 'Organization', 'name': 'Cranberry International'},
            'hasOccupation': {
                '@type': 'Occupation',
                'name': 'Project & Digital Commerce Executive',
                'occupationLocation': {'@type': 'City', 'name': 'Kuala Lumpur'},
            },
            'knowsAbout': ['Supply chain management', 'Strategic sourcing',
                           'Digital transformation', 'Operations management',
                           'Design and creative direction', 'E-commerce'],
            'sameAs': ['https://www.linkedin.com/in/gerrardkok/'],
        },
    ],
}

def _ver(text):
    return hashlib.sha256(text.encode('utf-8')).hexdigest()[:8]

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
<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="icon" href="assets/favicon-64.png" sizes="any" type="image/png">
<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<meta property="og:type" content="profile">
<meta property="og:site_name" content="Gerrard Kok">
<meta property="og:title" content="%(title)s">
<meta property="og:description" content="%(desc)s">
<meta property="og:url" content="%(url)s">
<meta property="og:image" content="%(url)sassets/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="%(ogalt)s">
<meta property="og:locale" content="en_MY">
<meta property="profile:first_name" content="Gerrard">
<meta property="profile:last_name" content="Kok">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="%(title)s">
<meta name="twitter:description" content="%(desc)s">
<meta name="twitter:image" content="%(url)sassets/og.jpg">
<meta name="twitter:image:alt" content="%(ogalt)s">
<link rel="preload" as="image" href="assets/figure-body.jpg" fetchpriority="high">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;600;800&amp;family=Inter:wght@400;500&amp;family=JetBrains+Mono:wght@400&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/site.css?v=%(cssv)s">
<script type="application/ld+json">%(ld)s</script>
</head>
<body>
%(body)s
<script src="assets/app.js?v=%(appv)s" defer></script>
</body>
</html>
''' % {'title': TITLE, 'desc': esc(DESC), 'url': SITE_URL,
       'ld': json.dumps(ld, ensure_ascii=False), 'body': markup.strip(),
       'ogalt': esc(OG_ALT),
       # GitHub Pages serves these with cache-control: max-age=600 and the
       # filenames never change, so a browser that has the page will keep
       # serving yesterday's stylesheet for ten minutes and a phone can hold
       # it far longer. Stamping the link with a hash of the bytes actually
       # written makes the URL change whenever the file does, so a deploy
       # lands immediately instead of needing a hard refresh.
       'cssv': _ver(css.strip() + '\n'), 'appv': _ver(app)}

# Answer engines are named explicitly rather than left to the wildcard: being
# citable in an AI answer is the point, and an unnamed crawler is one policy
# change away from being excluded by somebody's default.
AI_BOTS = ['GPTBot', 'OAI-SearchBot', 'ChatGPT-User', 'ClaudeBot', 'Claude-User',
           'anthropic-ai', 'PerplexityBot', 'Perplexity-User', 'Google-Extended',
           'Applebot-Extended', 'CCBot', 'Bytespider', 'Amazonbot', 'meta-externalagent']
robots = 'User-agent: *\nAllow: /\nDisallow: /src/\n\n'
for _bot in AI_BOTS:
    robots += 'User-agent: %s\nAllow: /\n\n' % _bot
robots += 'Sitemap: %ssitemap.xml\n' % SITE_URL
# lastmod tells Google when the page actually changed, so a recrawl is
# worth its while. Taken from the build, not hardcoded.
_lastmod = LASTMOD
sitemap = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
           '  <url>\n    <loc>%s</loc>\n    <lastmod>%s</lastmod>\n'
           '    <changefreq>monthly</changefreq>\n'
           '    <priority>1.0</priority>\n  </url>\n</urlset>\n') % (SITE_URL, _lastmod)

# ---------------------------------------------------------------- llms.txt
# A plain-text brief for answer engines, built from the same markup the page
# ships, so it cannot quietly drift out of step with what the site says. It
# repeats nothing that is not already on the page.
def _text(fragment):
    t = re.sub(r'(?i)<br[^>]*>', ' ', fragment)
    t = re.sub(r'<[^>]+>', ' ', t)
    for a, b_ in (('&amp;', '&'), ('&lt;', '<'), ('&gt;', '>'),
                  ('&#39;', "'"), ('&quot;', '"'), ('&nbsp;', ' ')):
        t = t.replace(a, b_)
    return re.sub(r'\s+', ' ', t).strip()

def _blocks(fragment):
    # split on block-level closers so separate paragraphs do not run together
    f = re.sub(r'(?i)</(p|h[1-6]|li|td|th|div|span)\s*>', '\x01', fragment)
    return [x for x in (_text(part) for part in f.split('\x01')) if x]

def _section(sid, drop=()):
    i = html.index('id="%s"' % sid)
    start = html.rindex('<section', 0, i)
    blocks = _blocks(html[start:html.index('</section>', start)])
    return '\n\n'.join(x for x in blocks if x not in drop)

# the hero's own line. Not "the first </p> after the h1" -- that one is whole
# sections away, and swept up the marquee and case 01 on the way.
_header = re.search(r'<header.*?</header>', html, re.S).group(0)
_hero = max(_blocks(_header), key=len)
_rows = []
for _r in re.findall(r'<tr>(.*?)</tr>', re.search(r'<table.*?</table>', html, re.S).group(0), re.S)[1:]:
    _c = [_text(c) for c in re.findall(r'<t[dh][^>]*>(.*?)</t[dh]>', _r, re.S)]
    if len(_c) == 3:
        _rows.append('- %s — %s, %s' % (_c[0], _c[1], _c[2]))

L = []
L.append('# Gerrard Kok')
L.append('')
L.append('> %s' % DESC)
L.append('')
L.append(_hero)
L.append('')
L.append('Portfolio: %s' % SITE_URL)
L.append('Last updated: %s' % LASTMOD)
L.append('')
L.append('## Disciplines')
L.append('')
for _p in projects:
    L.append('### %s — %s' % (_p['no'], _p['title']))
    L.append('')
    L.append('%s. %s' % (_p['cat'], _p['short']))
    L.append('')
L.append('## GK Design')
L.append('')
L.append(_section('studio', drop=('Studio', 'GK Design')))
L.append('')
L.append('## EcoSaver')
L.append('')
L.append(_section('ecosaver', drop=('Brand', 'EcoSaver')))
L.append('')
L.append('## Experience')
L.append('')
L.extend(_rows)
L.append('')
L.append('## Contact')
L.append('')
L.append('- Email: kok_gerrard@hotmail.com')
L.append('- LinkedIn: https://www.linkedin.com/in/gerrardkok/')
L.append('- Based in: Kuala Lumpur, Malaysia')
L.append('')
llms = '\n'.join(L)

# The figure clip and its poster are referenced by a fixed name too, so the
# same ten-minute cache that hid the stylesheet changes would hide a re-cut of
# the artwork. Stamp them from the bytes on disk, after they have been written.
def _stamp(doc):
    import re as _re
    def sub(m):
        rel = m.group(1)
        try:
            h = hashlib.sha256(io.open(rel, 'rb').read()).hexdigest()[:8]
        except OSError:
            return m.group(0)
        return '%s?v=%s' % (rel, h)
    return _re.sub(r'(assets/figure[A-Za-z0-9._-]*\.(?:webm|mov|jpg))(?!\?)', sub, doc)

html = _stamp(html)
print('index.html   %6d bytes' % wr('index.html', html))
print('site.css     %6d bytes' % wr('assets/site.css', css.strip() + '\n'))
print('app.js       %6d bytes' % wr('assets/app.js', app))
print('robots.txt   %6d bytes' % wr('robots.txt', robots))
print('sitemap.xml  %6d bytes' % wr('sitemap.xml', sitemap))
print('llms.txt     %6d bytes' % wr('llms.txt', llms))
# Google Search Console verification. Google re-checks this file
# periodically, so it has to keep being served; emitting it from the build
# means a clean rebuild cannot silently drop it and un-verify the property.
GSC_VERIFY = 'google37d794bbc1bf5ffc.html'
print('%-12s %6d bytes' % (GSC_VERIFY, wr(GSC_VERIFY, 'google-site-verification: %s\n' % GSC_VERIFY)))
wr('.nojekyll', '')
print('\nblobs used %d, all mapped; 5 cases expanded inline' % len(used))
