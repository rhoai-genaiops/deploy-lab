import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(CONSOLE+'catalog/ns/user1-canopy?catalogType=HelmChart'); pg.wait_for_timeout(7000)
    pg.get_by_text('GenAIOps Helm Charts',exact=False).first.click(); pg.wait_for_timeout(2500)
    pg.get_by_placeholder('Filter by keyword...').fill('gateway'); pg.wait_for_timeout(2000); print([t.inner_text()[:60].replace('\n',' / ') for t in pg.locator('article, .catalog-tile-pf').all()][:20])
    pg.screenshot(path='ch8/dbg-cat.png'); b.close()
