import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(RHOAI); pg.wait_for_timeout(6000); dismiss(pg)
    nav=pg.locator('nav').first
    nav.get_by_text('Develop & train',exact=True).first.click(); pg.wait_for_timeout(600)
    nav.get_by_role('link',name='Experiments').first.click(); pg.wait_for_timeout(7000)
    print(pg.url); pg.screenshot(path='ch6/dbg-exp.png')
    print(pg.locator('main').inner_text()[:800])
    b.close()
