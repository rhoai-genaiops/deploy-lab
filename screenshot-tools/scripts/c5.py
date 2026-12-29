import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(RHOAI); pg.wait_for_load_state('networkidle'); pg.wait_for_timeout(2500); dismiss(pg)
    nav=pg.locator('nav'); nav.get_by_text('Gen AI studio',exact=True).click(); pg.wait_for_timeout(500)
    nav.get_by_text('Prompts',exact=True).click(); pg.wait_for_timeout(4000)
    main=pg.locator('main'); btns=[x.inner_text()[:30] for x in main.get_by_role('button').all()]; print(pg.url, btns[:8])
    pg.screenshot(path='/tmp/shots/sj/w-prompts.png')
    b.close()
