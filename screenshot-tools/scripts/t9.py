import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p)
    pg.goto(RHOAI+'projects/user1-toolings?section=pipelines-projects'); pg.wait_for_load_state('load'); pg.wait_for_timeout(8000); dismiss(pg)
    nav=pg.locator('nav').first
    t=pg.locator('main h1').first.get_by_text('user1-toolings',exact=True).first
    boxes(pg,[Wide(nav.get_by_role('link',name='Projects').first,200), t, pg.get_by_role('tab',name='Pipelines').first]); shot(pg,'/tmp/shots/sj/ch4/dspa-ready.png')
    b.close()
