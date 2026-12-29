import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(RHOAI+'projects/user1-canopy'); pg.wait_for_load_state('networkidle'); pg.wait_for_timeout(3500); dismiss(pg)
    title=pg.locator('h1').filter(has_text='user1-canopy').first
    btn=pg.get_by_role('button',name='Create a workbench').first if pg.get_by_role('button',name='Create a workbench').count() else pg.get_by_role('link',name='Create a workbench').first
    boxes(pg,[TextBox(title),btn])
    shot(pg,'/tmp/shots/sj/ch3/create-workbench.png')
    btn.click(); pg.wait_for_timeout(5000); print(pg.url)
    pg.set_viewport_size({'width':1500,'height':2600}); pg.wait_for_timeout(1500)
    pg.screenshot(path='/tmp/shots/sj/w-wbform.png')
    print([ (i.get_attribute('id') or '')[:50] for i in pg.locator('main input').all()][:15])
    print([x.inner_text()[:40] for x in pg.locator('main button').all() if x.inner_text().strip()][:20])
    b.close()
