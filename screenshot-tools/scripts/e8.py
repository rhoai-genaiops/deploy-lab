import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
T=RHOAI+'observe-and-monitor/agent-traces/1/traces?workflowType=genai&workspace=user1-canopy&traceId=tr-fb704c828cb6796c6812340391741a3c'
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(T); pg.wait_for_load_state('networkidle'); pg.wait_for_timeout(7000); dismiss(pg); pg.mouse.move(5,5)
    a=pg.get_by_role('button',name='Assess'); boxes(pg,[a]); shot(pg,'/tmp/shots/sj/ch4/show-assessments.png')
    a.click(); pg.wait_for_timeout(2000); pg.get_by_role('button',name='Add expectation').click(); pg.wait_for_timeout(2000)
    pg.screenshot(path='/tmp/shots/sj/w-exp-form.png')
    print([(i.get_attribute('id'),i.get_attribute('placeholder'),i.get_attribute('type')) for i in pg.locator('input, textarea').all()])
    print([x.inner_text()[:30] for x in pg.get_by_role('button').all() if x.inner_text().strip()][-8:])
    b.close()
