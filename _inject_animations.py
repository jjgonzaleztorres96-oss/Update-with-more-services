#!/usr/bin/env python3
"""Inject animations.js script tag + bump CSS version to v=19 in all HTML pages."""
import os, re, glob

root = os.path.dirname(os.path.abspath(__file__))
html_files = sorted(glob.glob(os.path.join(root, '*.html')))
html_files = [f for f in html_files if 'preview' not in os.path.basename(f).lower()]

changed = 0
for path in html_files:
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()

    modified = False

    # Bump CSS version
    new_content = re.sub(r'styles\.css\?v=\d+', 'styles.css?v=19', content)
    if new_content != content:
        content = new_content
        modified = True

    # Inject animations.js before </body> if not already present
    if 'animations.js' not in content and '</body>' in content:
        content = content.replace('</body>', '  <script src="animations.js"></script>\n\n</body>', 1)
        modified = True

    if modified:
        with open(path, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f'  OK: {os.path.basename(path)}')
        changed += 1
    else:
        print(f'  SKIP: {os.path.basename(path)}')

print(f'\nDone. {changed}/{len(html_files)} files updated.')
