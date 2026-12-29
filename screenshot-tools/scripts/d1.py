import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(RHOAI); pg.wait_for_load_state('networkidle'); pg.wait_for_timeout(3000); dismiss(pg)
    boxes(pg,[pg.get_by_role('link',name='user1-canopy').first])
    shot(pg,'/tmp/shots/sj/ch3/openshift-ai.png',clip={'x':0,'y':0,'width':1500,'height':440})
    pg.get_by_role('link',name='user1-canopy').first.click(); pg.wait_for_timeout(5000); print(pg.url)
    pg.screenshot(path='/tmp/shots/sj/w-proj.png')
    print([x.inner_text()[:30] for x in pg.locator('main').get_by_role('button').all() if x.inner_text().strip()][:12])
    print([x.inner_text() for x in pg.get_by_role('tab').all()])
    b.close()
