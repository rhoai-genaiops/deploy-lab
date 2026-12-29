import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(CONSOLE+'helm/ns/user1-canopy'); pg.wait_for_load_state('load'); pg.wait_for_timeout(6000)
    nav=pg.locator('nav').first
    nav.get_by_text('Ecosystem',exact=True).first.click(); pg.wait_for_timeout(800)
    eco=nav.locator('button').filter(has_text='Ecosystem').first; helm=nav.get_by_role('link',name='Helm').first
    proj=pg.get_by_text('Project: user1-canopy').first
    create=pg.locator('main').get_by_role('button',name='Create').first
    pg.mouse.move(5,5); pg.wait_for_timeout(300)
    boxes(pg,[eco,helm,proj,create])
    shot(pg,'/tmp/shots/sj/ch2/add-helm.png')
    create.click(); pg.wait_for_timeout(1000)
    print([x.inner_text() for x in pg.get_by_role('menuitem').all()])
    pg.screenshot(path='/tmp/shots/sj/w-create-menu.png')
    b.close()
