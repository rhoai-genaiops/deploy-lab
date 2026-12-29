import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(CONSOLE+'monitoring/query-browser?namespace=ai501'); pg.wait_for_load_state('load'); pg.wait_for_timeout(9000)
    print(pg.url); pg.screenshot(path='/tmp/shots/sj/w-m1.png'); print(pg.locator('main').inner_text()[:500] if pg.locator('main').count() else pg.locator('body').inner_text()[:500])
    nav=pg.locator('nav').first; print(nav.inner_text()[:500])
    b.close()
