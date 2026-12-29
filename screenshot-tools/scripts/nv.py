import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(RHOAI); pg.wait_for_timeout(7000); dismiss(pg)
    nav=pg.locator('nav').first
    for g in ['Develop & train','Observe & monitor']:
        nav.get_by_text(g,exact=True).first.click(); pg.wait_for_timeout(600)
    print(nav.inner_text())
    b.close()
