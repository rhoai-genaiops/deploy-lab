import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(RHOAI+'observe-and-monitor/agent-traces/1/traces?workflowType=genai&workspace=user1-canopy'); pg.wait_for_load_state('load'); pg.wait_for_timeout(7000); dismiss(pg)
    ds=pg.locator('main').get_by_text('Datasets',exact=True).first; ds.click(); pg.wait_for_timeout(5000)
    pg.screenshot(path='/tmp/shots/sj/w-ds5.png')
    print(pg.url)
    b.close()
