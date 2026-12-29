import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
TR=RHOAI+'observe-and-monitor/agent-traces/1/traces?workflowType=genai&workspace=user1-canopy&traceId=tr-fb704c828cb6796c6812340391741a3c'
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(RHOAI+'observe-and-monitor/agent-traces/1/traces?workflowType=genai&workspace=user1-canopy'); pg.wait_for_load_state('load'); pg.wait_for_timeout(7000); dismiss(pg)
    pg.mouse.click(38,30); pg.wait_for_timeout(1200)
    pg.locator('main [role=row]').filter(has_text='Tea preparation').first.get_by_text('Tea preparation',exact=False).first.click(); pg.wait_for_timeout(5000)
    a=pg.get_by_role('button',name='Add to dataset'); a.hover(); pg.wait_for_timeout(800)
    boxes(pg,[a]); shot(pg,'/tmp/shots/sj/ch4/add-to-dataset.png')
    a.click(); pg.wait_for_timeout(2500)
    pg.get_by_role('button',name='Create dataset').click(); pg.wait_for_timeout(2000)
    pg.screenshot(path='/tmp/shots/sj/w-ds2.png')
    print(pg.locator('[role=dialog]').last.inner_text()[:1500])
    c.storage_state(path=STATE); b.close()
