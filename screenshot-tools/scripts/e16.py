import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(RHOAI+'observe-and-monitor/agent-traces/1/traces?workflowType=genai&workspace=user1-canopy'); pg.wait_for_load_state('load'); pg.wait_for_timeout(7000); dismiss(pg)
    pg.mouse.click(38,30); pg.wait_for_timeout(1200)
    pg.locator('main [role=row]').filter(has_text='Tea preparation').first.get_by_text('Tea preparation',exact=False).first.click(); pg.wait_for_timeout(5000)
    pg.get_by_role('button',name='Add to dataset').click(); pg.wait_for_timeout(3000)
    d=pg.locator('[role=dialog]').last
    row=d.locator('[role=row]').filter(has_text='eval').last
    row.locator('label.du-bois-light-checkbox-wrapper').click(); pg.wait_for_timeout(600)
    ex=d.get_by_role('button',name='Export'); pg.mouse.move(5,5); boxes(pg,[row,ex]); shot(pg,'/tmp/shots/sj/ch4/add-to-eval-dataset.png')
    ex.click(); pg.wait_for_timeout(3000); pg.screenshot(path='/tmp/shots/sj/w-ds3.png')
    b.close()
