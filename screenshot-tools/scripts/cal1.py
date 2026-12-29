import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
exec(open('k2.py').read().split('with sync_playwright')[0].replace("GenAIOps Helm Charts","Canopy Helm Charts"))
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(CONSOLE+'helm/ns/user1-canopy'); pg.wait_for_load_state('load'); pg.wait_for_timeout(7000)
    nav=pg.locator('nav').first
    if not nav.get_by_role('link',name='Helm').first.is_visible(): nav.get_by_text('Ecosystem',exact=True).first.click(); pg.wait_for_timeout(800)
    eco=nav.locator('button').filter(has_text='Ecosystem').first; helm=nav.get_by_role('link',name='Helm').first
    proj=pg.locator('button').filter(has_text='Project: user1-canopy').first
    create=pg.locator('main').get_by_role('button',name='Create').first
    create.click(); pg.wait_for_timeout(800); item=pg.get_by_role('menuitem',name='Helm release')
    boxes(pg,[eco,helm,proj,create,item]); shot(pg,'ch8/helm-release.png')
    catalog(pg,'Canopy Mcp Calendar','ch8/helm-calender.png'); form(pg,'ch8/helm-calender-2.png')
    b.close()
