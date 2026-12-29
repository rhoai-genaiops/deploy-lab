import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(RHOAI+'observe-and-monitor/agent-traces/1/traces?workflowType=genai&workspace=user1-canopy'); pg.wait_for_load_state('load'); pg.wait_for_timeout(7000); dismiss(pg)
    pg.mouse.click(38,30); pg.wait_for_timeout(1200)
    pg.locator('main [role=row]').filter(has_text='Tea preparation').first.get_by_text('Tea preparation',exact=False).first.click(); pg.wait_for_timeout(5000)
    pg.get_by_role('button',name='Add to dataset').click(); pg.wait_for_timeout(2500)
    pg.get_by_role('button',name='Create dataset').click(); pg.wait_for_timeout(2000)
    d=pg.locator('[role=dialog]').last
    inp=d.locator('input').first; inp.fill('eval'); pg.wait_for_timeout(500)
    boxes(pg,[inp, d.get_by_role('button',name='Create',exact=True)]); shot(pg,'/tmp/shots/sj/ch4/create-dataset.png')
    d.get_by_role('button',name='Create',exact=True).click(); pg.wait_for_timeout(3000)
    d=pg.locator('[role=dialog]').last
    print(d.inner_text()[:800])
    row=d.locator('tr').filter(has_text='eval').first
    row.locator('input[type=checkbox], input[type=radio]').first.check(); pg.wait_for_timeout(600)
    ex=d.get_by_role('button',name='Export'); boxes(pg,[row,ex]); shot(pg,'/tmp/shots/sj/ch4/add-to-eval-dataset.png')
    ex.click(); pg.wait_for_timeout(3000); pg.screenshot(path='/tmp/shots/sj/w-ds3.png')
    c.storage_state(path=STATE); b.close()
