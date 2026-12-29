import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(CONSOLE+'helm/ns/user1-canopy'); pg.wait_for_load_state('load'); pg.wait_for_timeout(7000)
    nav=pg.locator('nav').first
    nav.get_by_text('Ecosystem',exact=True).first.click(); pg.wait_for_timeout(800)
    eco=nav.locator('button').filter(has_text='Ecosystem').first; helm=nav.get_by_role('link',name='Helm').first
    proj=pg.locator('button').filter(has_text='Project: user1-canopy').first
    create=pg.locator('main').get_by_role('button',name='Create').first
    create.click(); pg.wait_for_timeout(800); item=pg.get_by_role('menuitem',name='Helm release')
    boxes(pg,[eco,helm,proj,create,item])
    shot(pg,'/tmp/shots/sj/ch3/canopy-be-helm-releases.png')
    item.click(); pg.wait_for_timeout(7000)
    pg.get_by_text('Canopy Helm Charts',exact=False).first.click(); pg.wait_for_timeout(2500)
    card=pg.locator('article, .catalog-tile-pf').filter(has_text='Canopy Backend').first
    lab=pg.locator('label').filter(has_text='Canopy Helm Charts').first
    boxes(pg,[lab,card]); shot(pg,'/tmp/shots/sj/ch3/canopy-be-helm.png')
    card.click(); pg.wait_for_timeout(2500)
    pg.screenshot(path='/tmp/shots/sj/w-be-panel.png')
    b.close()
