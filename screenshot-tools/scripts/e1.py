import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(RHOAI); pg.wait_for_load_state('networkidle'); pg.wait_for_timeout(3000); dismiss(pg)
    nav=pg.locator('nav'); nav.get_by_text('Develop & train',exact=True).click(); pg.wait_for_timeout(600)
    print([x.inner_text() for x in nav.get_by_role('link').all()][:30])
    nav.get_by_text('Experiments',exact=True).click(); pg.wait_for_timeout(7000); print(pg.url)
    pg.screenshot(path='/tmp/shots/sj/w-exp.png')
    print([x.inner_text()[:30] for x in pg.locator('main').get_by_role('button').all() if x.inner_text().strip()][:10])
    b.close()
