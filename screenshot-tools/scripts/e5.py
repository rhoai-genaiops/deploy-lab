import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(RHOAI+'observe-and-monitor/agent-traces/1/overview/usage?workflowType=genai&workspace=user1-canopy'); pg.wait_for_load_state('networkidle'); pg.wait_for_timeout(6000); dismiss(pg)
    tr=pg.locator('main').get_by_text('Traces',exact=True).first; tr.click(); pg.wait_for_timeout(6000); print(pg.url)
    pg.mouse.move(5,5)
    boxes(pg,[tr]); shot(pg,'/tmp/shots/sj/ch4/mlflow-traces-2.png')
    pg.screenshot(path='/tmp/shots/sj/w-tl.png')
    rows=pg.locator('main [role=row], main tr'); print('rows', rows.count(), [r.inner_text()[:80].replace('\n',' | ') for r in rows.all()[:5]])
    b.close()
