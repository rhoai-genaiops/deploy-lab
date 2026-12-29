import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(RHOAI+'gen-ai-studio/playground/user1-canopy'); pg.wait_for_load_state('load'); pg.wait_for_timeout(9000); dismiss(pg)
    print([t.inner_text() for t in pg.get_by_role('tab').all()])
    pg.screenshot(path='ch6/dbg-pg.png')
    pt=pg.get_by_role('tab',name='Prompt')
    if pt.count(): pt.first.click(); pg.wait_for_timeout(1500); pg.screenshot(path='ch6/dbg-pg2.png'); print(pg.locator('textarea').count(), [t.get_attribute('placeholder') for t in pg.locator('textarea').all()])
    b.close()
