import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(CONSOLE+'helm/ns/user1-canopy'); pg.wait_for_load_state('load'); pg.wait_for_timeout(6000)
    nav=pg.locator('nav').first
    nav.get_by_text('Ecosystem',exact=True).first.click(); pg.wait_for_timeout(800)
    eco=nav.locator('button').filter(has_text='Ecosystem').first; helm=nav.get_by_role('link',name='Helm').first
    proj=pg.locator('button').filter(has_text='Project: user1-canopy').first
    create=pg.locator('main').get_by_role('button',name='Create').first
    create.click(); pg.wait_for_timeout(800)
    item=pg.get_by_role('menuitem',name='Helm release')
    boxes(pg,[eco,helm,proj,create,item])
    shot(pg,'/tmp/shots/sj/ch2/add-helm.png')
    item.click(); pg.wait_for_timeout(6000); print(pg.url)
    pg.screenshot(path='/tmp/shots/sj/w-catalog.png')
    print(pg.locator('main').inner_text()[:600].replace('\n',' | '))
    b.close()
