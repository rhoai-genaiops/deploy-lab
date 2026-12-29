import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
TR=RHOAI+'observe-and-monitor/agent-traces/1/traces?workflowType=genai&workspace=user1-canopy&traceId=tr-fb704c828cb6796c6812340391741a3c'
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(RHOAI+'observe-and-monitor/agent-traces/1/traces?workflowType=genai&workspace=user1-canopy'); pg.wait_for_load_state('load'); pg.wait_for_timeout(7000); dismiss(pg)
    pg.mouse.click(38,30); pg.wait_for_timeout(1000)
    pg.goto(TR); pg.wait_for_timeout(7000)
    for el in pg.locator('button[aria-label], button[title]').all():
        try:
            bb=el.bounding_box()
            if bb and bb['y']<50: print(el.get_attribute('aria-label'), el.get_attribute('title'), bb['x'])
        except: pass
    pg.screenshot(path='/tmp/shots/sj/w-tr.png')
    c.storage_state(path=STATE); b.close()
