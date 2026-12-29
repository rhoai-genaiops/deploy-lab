import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(RHOAI+'observe-and-monitor/agent-traces/1/traces?workflowType=genai&workspace=user1-canopy'); pg.wait_for_load_state('load'); pg.wait_for_timeout(7000); dismiss(pg)
    pg.locator('main').get_by_text('Evaluation runs',exact=True).first.click(); pg.wait_for_timeout(6000); pg.mouse.move(5,5)
    pg.screenshot(path='/tmp/shots/sj/w-er1.png'); print(pg.url)
    pg.locator('main').get_by_text('resilient-ray-254').first.click(); pg.wait_for_timeout(6000); pg.mouse.move(5,5)
    pg.screenshot(path='/tmp/shots/sj/w-er2.png'); print(pg.url)
    b.close()
