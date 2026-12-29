import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(RHOAI); pg.wait_for_load_state('networkidle'); pg.wait_for_timeout(3000); dismiss(pg)
    nav=pg.locator('nav'); nav.get_by_text('Observe & monitor',exact=True).click(); pg.wait_for_timeout(600)
    print([x.inner_text() for x in nav.get_by_role('link').all()])
    nav.get_by_text('Agent traces',exact=False).first.click(); pg.wait_for_timeout(8000); print(pg.url)
    pg.screenshot(path='/tmp/shots/sj/w-agent.png')
    print([x.inner_text()[:30] for x in pg.locator('main').get_by_role('button').all() if x.inner_text().strip()][:12])
    b.close()
