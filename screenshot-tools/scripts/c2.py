import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(RHOAI); pg.wait_for_load_state('networkidle'); pg.wait_for_timeout(2500); dismiss(pg)
    nav=pg.locator('nav')
    nav.get_by_text('Gen AI studio',exact=True).click(); pg.wait_for_timeout(600)
    nav.get_by_text('Playground',exact=True).click(); pg.wait_for_timeout(3500)
    pg.locator('main').get_by_role('button',name='ai501').click(); pg.wait_for_timeout(800)
    pg.get_by_role('menuitem',name='user1-canopy').first.click(); pg.wait_for_timeout(3500)
    grp=nav.locator('button').filter(has_text='Gen AI studio').first
    item=nav.get_by_role('link').filter(has_text='Playground').first
    proj=pg.locator('main').get_by_role('button',name='user1-canopy').first
    create=pg.get_by_role('button',name='Create playground')
    boxes(pg,[grp,item,proj,create])
    shot(pg,'/tmp/shots/sj/ch2/genai-playground.png')
    create.click(); pg.wait_for_timeout(3000)
    pg.screenshot(path='/tmp/shots/sj/w-dialog.png')
    m=pg.locator('.pf-v6-c-modal-box').first
    print([x.inner_text()[:60] for x in m.locator('tr').all()][:8]); print([x.inner_text() for x in m.get_by_role('button').all()])
    save(c); b.close()
