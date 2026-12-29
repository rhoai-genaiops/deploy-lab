import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(CONSOLE+'topology/ns/user1-canopy?view=graph'); pg.wait_for_load_state('load'); pg.wait_for_timeout(9000)
    for t in ['Skip tour','Close','Got it']:
        try: pg.get_by_role('button',name=t).first.click(timeout=1500)
        except Exception: pass
    link=pg.locator('a[href*="canopy-ui-user1-canopy"]').first
    print('link', link.count(), link.bounding_box() if link.count() else None)
    pg.screenshot(path='/tmp/shots/sj/w-topo.png')
    b.close()
