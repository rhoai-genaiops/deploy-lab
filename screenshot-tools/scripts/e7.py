import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
T=RHOAI+'observe-and-monitor/agent-traces/1/traces?workflowType=genai&workspace=user1-canopy&traceId=tr-fb704c828cb6796c6812340391741a3c'
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(T); pg.wait_for_load_state('networkidle'); pg.wait_for_timeout(7000); dismiss(pg)
    pg.mouse.move(5,5)
    cards=[pg.get_by_text(t,exact=True).first.locator('xpath=ancestor::div[contains(@class,"") ][2]') for t in []]
    pg.screenshot(path='/tmp/shots/sj/ch4/mlflow-trace-3.png')
    pg.get_by_role('button',name='Assess').click(); pg.wait_for_timeout(2500)
    pg.screenshot(path='/tmp/shots/sj/w-assess.png')
    print([x.inner_text()[:30] for x in pg.get_by_role('button').all() if x.inner_text().strip()][:40])
    print([x.inner_text()[:30] for x in pg.get_by_role('menuitem').all()])
    b.close()
