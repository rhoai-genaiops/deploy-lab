import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p,1500,850); pg.goto(CONSOLE+'helm/ns/user1-canopy'); pg.wait_for_load_state('load'); pg.wait_for_timeout(8000)
    print(pg.url)
    eco=pg.get_by_role('button',name='Ecosystem').first
    if eco.get_attribute('aria-expanded')!='true': eco.click(); pg.wait_for_timeout(800)
    helm=pg.locator('nav a',has_text='Helm').first
    row=pg.locator('tr',has=pg.get_by_role('link',name='canopy-backend',exact=True)).first
    row.locator('button[aria-label="Kebab toggle"], button[data-test-id="kebab-button"], td:last-child button').first.click(); pg.wait_for_timeout(1000)
    up=pg.get_by_role('menuitem',name='Upgrade').first
    pg.mouse.move(5,5)
    boxes(pg,[helm, row, up])
    shot(pg,'/tmp/shots/sj/ch9/tiny-backend-upgrade.png')
    b.close()
