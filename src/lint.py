"""Check both artboards for unresolved {{holes}} and unbalanced tags.

    python3 src/lint.py

Run it after editing an artboard and before building: an unclosed tag in the
source silently produces a broken page, and the build does not catch it.
"""
import io, os, re, sys
from html.parser import HTMLParser

PROJECT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'project')
VOID = {'img','br','hr','meta','link','input','source','path','rect','circle','use','feTurbulence','filter'}

for f in ['Main.dc.html','Mobile.dc.html']:
    src = io.open(os.path.join(PROJECT, f), encoding='utf-8').read()
    # 1. holes
    holes = sorted(set(re.findall(r'\{\{\s*([A-Za-z_][\w.]*)\s*\}\}', src)))
    body = src.split('<script type="text/x-dc"')[1] if '<script type="text/x-dc"' in src else ''
    missing = []
    loopvars = set(re.findall(r'as="(\w+)"', src))
    for h in holes:
        root = h.split('.')[0]
        if root in loopvars: continue
        if re.search(r'\b' + re.escape(root) + r'\s*:', body) or re.search(r'\b' + re.escape(root) + r'\b', body):
            continue
        missing.append(h)
    # 2. tag balance
    stack, errs = [], []
    class P(HTMLParser):
        def handle_starttag(self, tag, attrs):
            if tag not in VOID: stack.append(tag)
        def handle_endtag(self, tag):
            if tag in VOID: return
            if not stack: errs.append('extra </%s>' % tag); return
            if stack[-1] != tag:
                errs.append('</%s> closes <%s>' % (tag, stack[-1]))
                if tag in stack:
                    while stack and stack.pop() != tag: pass
                return
            stack.pop()
    p = P(convert_charrefs=True); p.feed(src)
    print('%-16s holes=%d  unresolved=%s  unclosed=%s  errors=%s'
          % (f, len(holes), missing or 'none', stack or 'none', errs[:4] or 'none'))
