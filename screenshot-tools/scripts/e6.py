import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
T=RHOAI+'observe-and-monitor/agent-traces/1/traces?workflowType=genai&workspace=user1-canopy'
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(T); pg.wait_for_load_state('networkidle'); pg.wait_for_timeout(7000); dismiss(pg)
    row=pg.locator('main [role=row]').filter(has_text='Tea preparation').first
    tr=pg.locator('main').get_by_text('Traces',exact=True).first
    pg.mouse.move(5,5); boxes(pg,[tr,row]); shot(pg,'/tmp/shots/sj/ch4/traces.png')
    row.get_by_text('Tea preparation',exact=False).first.click(); pg.wait_for_timeout(5000); print(pg.url)
    pg.screenshot(path='/tmp/shots/sj/w-trace.png')
    print([x.inner_text()[:30] for x in pg.get_by_role('button').all() if x.inner_text().strip()][:40])
    b.close()
