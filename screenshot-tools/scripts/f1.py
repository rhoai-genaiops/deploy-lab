import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
O='/tmp/shots/sj/ch12/'
with sync_playwright() as p:
    b,c,pg=start(p,1500,850)
    pg.goto(RHOAI+'projects/user1-canopy?section=workbenches'); pg.wait_for_load_state('load'); pg.wait_for_timeout(8000); dismiss(pg)
    pg.mouse.move(5,5)
    boxes(pg,[pg.locator('nav a',has_text='Projects').first, pg.get_by_role('tab',name='Workbenches')])
    shot(pg,O+'userx-project.png')
    row=pg.locator('tbody tr').first
    row.locator('button[aria-label="Kebab toggle"]').first.click(); pg.wait_for_timeout(800)
    ed=pg.get_by_role('menuitem',name='Edit workbench')
    pg.mouse.move(5,5); boxes(pg,[row.locator('button[aria-label="Kebab toggle"]').first, ed])
    shot(pg,O+'edit-workbench.png')
    ed.click(); pg.wait_for_timeout(5000)
    cz=pg.get_by_text('Customize resource requests and limits').first
    cz.scroll_into_view_if_needed()
    if pg.locator('input[aria-label="Input"]').count()==0: cz.click(); pg.wait_for_timeout(1000)
    ins=pg.locator('input[aria-label="Input"]')
    ins.nth(2).fill('8'); ins.nth(3).fill('8'); pg.wait_for_timeout(500)
    pg.get_by_text('Deployment size').first.evaluate("e=>e.scrollIntoView({block:'start'})"); pg.wait_for_timeout(800)
    mem=[ins.nth(2).locator('xpath=ancestor::*[contains(@class,"form__group")][1]'), ins.nth(3).locator('xpath=ancestor::*[contains(@class,"form__group")][1]')]
    upd=pg.get_by_role('button',name='Update workbench')
    pg.mouse.move(5,5); boxes(pg,mem+[upd])
    shot(pg,O+'set-memory.png')
    ins=pg.locator('input[aria-label="Input"]'); print([ins.nth(i).input_value() for i in range(4)])
    upd.click(); pg.wait_for_timeout(6000); print(pg.url)
    b.close()
