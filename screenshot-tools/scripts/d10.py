import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
U=CONSOLE+'helm-releases/ns/user1-canopy/canopy-ui/upgrade?actionOrigin=topology'
with sync_playwright() as p:
    b,c,pg=start(p,1500,1150); pg.goto(U); pg.wait_for_load_state('load'); pg.wait_for_timeout(8000)
    print('form checked?', pg.locator('#form-radiobutton-editorType-form-field').is_checked())
    pg.locator('#form-radiobutton-editorType-form-field').check(); pg.wait_for_timeout(2000)
    sch=pg.get_by_role('button',name='Canopy UI Helm Chart Values Schema')
    if sch.count() and sch.get_attribute('aria-expanded')!='true': sch.click(); pg.wait_for_timeout(1000)
    print([ (i.get_attribute('id') or '')[:40] for i in pg.locator('main input').all()][:25])
    print([x.inner_text()[:40] for x in pg.locator('main button').all() if x.inner_text().strip()][:20])
    pg.screenshot(path='/tmp/shots/sj/w-upg.png'); b.close()
