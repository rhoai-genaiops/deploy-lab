import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(CONSOLE+'topology/ns/user1-canopy?view=graph'); pg.wait_for_load_state('load'); pg.wait_for_timeout(9000)
    try: pg.get_by_role('button',name='Fit to Screen').click(timeout=3000)
    except Exception:
        pg.locator('#fit-to-screen, [aria-label*="Fit" i]').first.click()
    pg.wait_for_timeout(2500)
    link=pg.locator('a[href*="canopy-ui-user1-canopy"]').first
    pg.mouse.move(5,5); pg.wait_for_timeout(300)
    boxes(pg,[pg.locator('button').filter(has_text='Project: user1-canopy').first, link],pad=4)
    shot(pg,'/tmp/shots/sj/ch2/canopy-ui-ocp.png')
    b.close()
