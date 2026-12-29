import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
O='/tmp/shots/sj/ch11/'
with sync_playwright() as p:
    b,c,pg=start(p,1500,850)
    pg.goto(RHOAI+'maas/keys-and-subs'); pg.wait_for_load_state('load'); pg.wait_for_timeout(7000); dismiss(pg)
    t=pg.get_by_role('tab',name='My subscriptions'); t.click(); pg.wait_for_timeout(3000)
    print(pg.locator('main').inner_text()[:1200])
    pg.screenshot(path=O+'dbg-subs.png')
    pg.get_by_role('tab',name='API keys').click(); pg.wait_for_timeout(2000)
    print('---'); print(pg.locator('main').inner_text()[:500])
    print([x.inner_text() for x in pg.locator('main button').all()])
    b.close()
