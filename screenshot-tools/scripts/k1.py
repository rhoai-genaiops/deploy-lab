import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
def catalog(pg, name, out_card):
    pg.goto(CONSOLE+'catalog/ns/user1-canopy?catalogType=HelmChart'); pg.wait_for_load_state('load'); pg.wait_for_timeout(7000)
    pg.get_by_text('GenAIOps Helm Charts',exact=False).first.click(); pg.wait_for_timeout(2500)
    card=pg.locator('article, .catalog-tile-pf').filter(has=pg.get_by_text(name,exact=True)).first
    lab=pg.locator('label').filter(has_text='GenAIOps Helm Charts').first
    card.scroll_into_view_if_needed(); pg.mouse.move(5,5)
    boxes(pg,[lab,card]); shot(pg,out_card)
    card.click(); pg.wait_for_timeout(2500)
    pg.get_by_role('link',name='Create').first.click() if pg.get_by_role('link',name='Create').count() else pg.get_by_role('button',name='Create').first.click()
    pg.wait_for_timeout(7000)
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(CONSOLE+'helm/ns/user1-canopy'); pg.wait_for_load_state('load'); pg.wait_for_timeout(7000)
    nav=pg.locator('nav').first
    if not nav.get_by_role('link',name='Helm').first.is_visible(): nav.get_by_text('Ecosystem',exact=True).first.click(); pg.wait_for_timeout(800)
    eco=nav.locator('button').filter(has_text='Ecosystem').first; helm=nav.get_by_role('link',name='Helm').first
    proj=pg.locator('button').filter(has_text='Project: user1-canopy').first
    create=pg.locator('main').get_by_role('button',name='Create').first
    create.click(); pg.wait_for_timeout(800); item=pg.get_by_role('menuitem',name='Helm release')
    boxes(pg,[eco,helm,proj,create,item]); shot(pg,'/tmp/shots/sj/ch4/dspa-helm-1.png')
    catalog(pg,'S4','/tmp/shots/sj/ch4/s4-helm.png')
    pg.screenshot(path='/tmp/shots/sj/w-s4form.png'); print(pg.locator('main').inner_text()[:700])
    b.close()
