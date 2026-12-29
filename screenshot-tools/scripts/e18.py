import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(RHOAI+'observe-and-monitor/agent-traces/1/datasets?workflowType=genai&workspace=user1-canopy'); pg.wait_for_load_state('load'); pg.wait_for_timeout(7000); dismiss(pg)
    pg.mouse.click(38,30); pg.wait_for_timeout(1000)
    pg.locator('main').get_by_text('eval',exact=True).first.click(); pg.wait_for_timeout(5000); pg.mouse.move(5,5)
    boxes(pg,[pg.locator('main').get_by_text('Datasets',exact=True).first, pg.locator('main [role=row]').filter(has_text='length').first]); shot(pg,'/tmp/shots/sj/ch4/new-dataset.png')
    b.close()
