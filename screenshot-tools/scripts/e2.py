import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(RHOAI); pg.wait_for_load_state('networkidle'); pg.wait_for_timeout(3000); dismiss(pg)
    nav=pg.locator('nav'); nav.get_by_text('Develop & train',exact=True).click(); pg.wait_for_timeout(600)
    nav.get_by_text('Experiments',exact=True).click(); pg.wait_for_timeout(7000)
    main=pg.locator('main'); link=main.get_by_role('link',name='summarization').first
    boxes(pg,[nav.locator('button').filter(has_text='Develop & train').first, nav.get_by_role('link',name='Experiments').first, main.get_by_role('button',name='user1-canopy').first, link])
    shot(pg,'/tmp/shots/sj/ch4/mlflow-traces.png')
    link.click(); pg.wait_for_timeout(8000); print(pg.url, 'frames', [f.url[:90] for f in pg.frames])
    pg.screenshot(path='/tmp/shots/sj/w-expdetail.png')
    print([x.inner_text()[:25] for x in pg.get_by_role('tab').all()][:15])
    b.close()
