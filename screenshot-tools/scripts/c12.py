import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(CONSOLE+'helm/all-namespaces'); pg.wait_for_load_state('load'); pg.wait_for_timeout(6000)
    pg.get_by_text('Project: All Projects').first.click(); pg.wait_for_timeout(1000)
    pg.screenshot(path='/tmp/shots/sj/w-projmenu.png')
    pg.get_by_role('menuitem',name='user1-canopy').first.click() if pg.get_by_role('menuitem',name='user1-canopy').count() else pg.get_by_text('user1-canopy',exact=True).first.click()
    pg.wait_for_timeout(5000); print(pg.url)
    pg.screenshot(path='/tmp/shots/sj/w-helm2.png'); print([x.inner_text()[:30] for x in pg.locator('main').get_by_role('button').all() if x.inner_text().strip()][:8]); print([x.inner_text() for x in pg.get_by_role('tab').all()])
    b.close()
