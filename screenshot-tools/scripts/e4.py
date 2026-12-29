import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(RHOAI); pg.wait_for_load_state('networkidle'); pg.wait_for_timeout(3000); dismiss(pg)
    nav=pg.locator('nav'); nav.get_by_text('Observe & monitor',exact=True).click(); pg.wait_for_timeout(600)
    nav.get_by_text('Agent traces',exact=True).click(); pg.wait_for_timeout(7000)
    main=pg.locator('main'); link=main.get_by_role('link',name='summarization').first
    boxes(pg,[nav.locator('button').filter(has_text='Observe & monitor').first, nav.get_by_role('link',name='Agent traces').first, main.get_by_role('button',name='user1-canopy').first, link])
    shot(pg,'/tmp/shots/sj/ch4/mlflow-traces.png')
    link.click(); pg.wait_for_timeout(9000); print(pg.url)
    pg.screenshot(path='/tmp/shots/sj/w-trace-list.png')
    b.close()
