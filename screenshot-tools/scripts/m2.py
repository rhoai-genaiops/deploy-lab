import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
O='/tmp/shots/sj/ch11/'
with sync_playwright() as p:
    b,c,pg=start(p,1500,850)
    pg.goto(RHOAI+'maas/keys-and-subs'); pg.wait_for_load_state('load'); pg.wait_for_timeout(7000); dismiss(pg)
    t=pg.get_by_role('tab',name='My subscriptions'); t.click(); pg.wait_for_timeout(3000)
    print(pg.locator('main').inner_text()[:600])
    pg.mouse.move(5,5)
    boxes(pg,[pg.locator('nav a',has_text='API keys').first, t])
    shot(pg,O+'maas-no-subscription.png')
    b.close()
