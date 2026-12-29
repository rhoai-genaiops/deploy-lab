import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(CONSOLE+'catalog/ns/user1-canopy?catalogType=HelmChart'); pg.wait_for_load_state('load'); pg.wait_for_timeout(7000)
    pg.get_by_text('Canopy Helm Charts',exact=False).first.click(); pg.wait_for_timeout(2000)
    pg.locator('article, .catalog-tile-pf').filter(has_text='Canopy UI').first.click() if pg.locator('article, .catalog-tile-pf').filter(has_text='Canopy UI').count() else pg.get_by_text('Canopy Ui',exact=True).first.click()
    pg.wait_for_timeout(2000); pg.get_by_role('link',name='Create').first.click() if pg.get_by_role('link',name='Create').count() else pg.get_by_role('button',name='Create').first.click()
    pg.wait_for_timeout(7000); print(pg.url)
    pg.screenshot(path='/tmp/shots/sj/w-form.png')
    print([ (i.get_attribute('id') or '')[:60] for i in pg.locator('main input').all()][:20])
    print([x.inner_text()[:50] for x in pg.locator('main button').all() if x.inner_text().strip()][:15])
    b.close()
