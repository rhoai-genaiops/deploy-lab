import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(RHOAI+'ai-hub/models/deployments/internal/user1-canopy'); pg.wait_for_timeout(8000); dismiss(pg)
    print(pg.locator('main').inner_text()[:900])
    row=pg.locator('main tr').filter(has_text='tinyllama').first
    st=row.get_by_text('Started',exact=False).first
    nav=pg.locator('nav').first; tab=pg.get_by_role('tab',name='Deployments').first
    pg.mouse.move(5,5); boxes(pg,[tab,row]); shot(pg,'ch9/tiny-deployed.png')
    ie=row.get_by_text('Internal endpoint',exact=False).first
    if not ie.count(): ie=row.get_by_role('button').filter(has_text='endpoint').first
    print('ie',ie.count()); ie.click(); pg.wait_for_timeout(1500)
    pop=pg.locator('[role=dialog], .pf-v6-c-popover').last; print(pop.inner_text()[:400])
    pg.mouse.move(5,5); boxes(pg,[ie,pop]); shot(pg,'ch9/tiny-endpoint.png')
    b.close()
