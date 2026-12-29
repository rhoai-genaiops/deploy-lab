import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(RHOAI+'develop-train/mlflow/experiments?workspace=user1-toolings'); pg.wait_for_load_state('load'); pg.wait_for_timeout(8000); dismiss(pg)
    nav=pg.locator('nav').first
    if not nav.get_by_role('link',name='Experiments').first.is_visible(): nav.get_by_text('Develop & train',exact=True).first.click(); pg.wait_for_timeout(600)
    link=pg.locator('main').get_by_role('link',name='summarization').first
    proj=pg.locator('main').get_by_text('user1-toolings').first
    pg.mouse.move(5,5); boxes(pg,[Wide(nav.get_by_role('link',name='Experiments').first,200),proj,link]); shot(pg,'ch6/model-training-tab.png')
    link.click(); pg.wait_for_timeout(8000)
    print(pg.url); pg.screenshot(path='ch6/dbg-sumexp.png')
    print(pg.locator('main').inner_text()[:1200])
    b.close()
