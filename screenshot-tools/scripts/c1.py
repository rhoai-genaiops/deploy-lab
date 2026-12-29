import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(RHOAI); pg.wait_for_load_state('networkidle'); pg.wait_for_timeout(3000); dismiss(pg); pg.wait_for_timeout(800)
    boxes(pg,[pg.get_by_role('link',name='user1-canopy').first])
    shot(pg,'/tmp/shots/sj/ch2/openshift-ai.png',clip={'x':0,'y':0,'width':1500,'height':440})
    nav=pg.locator('nav')
    nav.get_by_text('Gen AI studio',exact=True).click(); pg.wait_for_timeout(600)
    nav.get_by_text('Playground',exact=True).click(); pg.wait_for_timeout(4000)
    sel=pg.locator('main button').filter(has_text='Project').first
    print('url',pg.url, [x.inner_text()[:40] for x in pg.locator('main button').all()][:8])
    pg.screenshot(path='/tmp/shots/sj/w-play.png')
    save(c); b.close()
