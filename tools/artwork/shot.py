import glob, os
from playwright.sync_api import sync_playwright
os.chdir('/w')
with sync_playwright() as p:
    b = p.chromium.launch()
    for f in sorted(glob.glob('*.svg')):
        n = f[:-4]
        w, h = (256, 256) if n.endswith('-icon') else (1600, 400)
        pg = b.new_page(viewport={'width': w, 'height': h})
        pg.goto(f'file:///w/{f}')
        pg.screenshot(path=f'{n}.png', omit_background=True)
        pg.close()
    if os.path.exists('sheet.html'):
        pg = b.new_page(viewport={'width': 900, 'height': 1150})
        pg.goto('file:///w/sheet.html'); pg.screenshot(path='sheet.png', full_page=True)
    b.close()
print('rendered')
