import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
exec(open('k2.py').read().split('with sync_playwright')[0].split('from lib import *')[1])
with sync_playwright() as p:
    b,c,pg=start(p)
    pg.goto(CONSOLE+'catalog/ns/user1-canopy?catalogType=HelmChart'); pg.wait_for_load_state('load'); pg.wait_for_timeout(7000)
    pg.get_by_text('GenAIOps Helm Charts',exact=False).first.click(); pg.wait_for_timeout(2000)
    pg.get_by_placeholder('Filter by keyword...').fill('Dspa'); pg.wait_for_timeout(2000)
    pg.locator('article, .catalog-tile-pf').filter(has=pg.get_by_text('Dspa',exact=True)).first.click(); pg.wait_for_timeout(2500)
    pg.get_by_role('link',name='Create').first.click() if pg.get_by_role('link',name='Create').count() else pg.get_by_role('button',name='Create').first.click()
    pg.wait_for_timeout(7000)
    form(pg,'/tmp/shots/sj/ch4/dspa-helm-3.png')
    b.close()
