import sys,re; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
O='/tmp/shots/sj/ch10/'
with sync_playwright() as p:
    b,c,pg=start(p,1500,850)
    pg.goto(RHOAI+'projects/user1-canopy?section=workbenches'); pg.wait_for_load_state('load'); pg.wait_for_timeout(8000); dismiss(pg)
    row=pg.locator('tbody tr').first
    row.locator('button[aria-label="Kebab toggle"]').first.click(); pg.wait_for_timeout(800)
    ed=pg.get_by_role('menuitem',name='Edit workbench')
    pg.mouse.move(5,5)
    boxes(pg,[pg.locator('nav a',has_text='Projects').first, pg.get_by_role('tab',name='Workbenches'), ed])
    shot(pg,O+'edit-workbench.png')
    ed.click(); pg.wait_for_timeout(5000)
    cz=pg.get_by_text('Customize resource requests and limits').first
    cz.scroll_into_view_if_needed()
    if pg.locator('input[aria-label="Input"]').count()==0: cz.click(); pg.wait_for_timeout(1000)
    ins=pg.locator('input[aria-label="Input"]'); print('inputs',ins.count(),[ins.nth(i).input_value() for i in range(ins.count())])
    for i,v in enumerate(['3','4','6','8']):
        ins.nth(i).fill(v); 
    pg.get_by_text('Deployment size').first.evaluate("e=>e.scrollIntoView({block:'start'})"); pg.wait_for_timeout(800)
    grpbox=ins.nth(0).locator('xpath=ancestor::*[count(.//input[@aria-label="Input"])>=4][1]')
    pg.mouse.move(5,5); boxes(pg,[grpbox])
    shot(pg,O+'cpu-memory.png')
    print([pg.locator('input[aria-label="Input"]').nth(i).input_value() for i in range(4)])
    b.close()
