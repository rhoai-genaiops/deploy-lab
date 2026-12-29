import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(CONSOLE+'catalog/ns/user1-canopy?catalogType=HelmChart'); pg.wait_for_load_state('load'); pg.wait_for_timeout(7000)
    pg.get_by_text('Canopy Helm Charts',exact=False).first.click(); pg.wait_for_timeout(2500)
    card=pg.locator('[data-test-id*="canopy-ui"], .catalog-tile-pf, article').filter(has_text='Canopy UI').first
    lab=pg.get_by_label('Canopy Helm Charts', exact=False).first
    lab_box=pg.locator('label').filter(has_text='Canopy Helm Charts').first
    print('cards', pg.locator('main').inner_text()[pg.locator('main').inner_text().find('items'):][:300].replace('\n',' | '))
    boxes(pg,[lab_box, card])
    shot(pg,'/tmp/shots/sj/ch2/canopy-helm.png')
    card.click(); pg.wait_for_timeout(2500)
    pg.screenshot(path='/tmp/shots/sj/w-panel.png')
    b.close()
