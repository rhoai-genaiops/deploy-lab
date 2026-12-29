import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p)
    for name,out in [('S4','s4-helm'),('Dspa','dspa-helm-2')]:
        pg.goto(CONSOLE+'catalog/ns/user1-canopy?catalogType=HelmChart'); pg.wait_for_load_state('load'); pg.wait_for_timeout(7000)
        pg.get_by_text('GenAIOps Helm Charts',exact=False).first.click(); pg.wait_for_timeout(2000)
        kw=pg.get_by_placeholder('Filter by keyword...'); kw.fill(name); pg.wait_for_timeout(2000); kw.blur()
        pg.evaluate("document.querySelectorAll('*').forEach(e=>{if(e.scrollTop>0) e.scrollTop=0})"); pg.wait_for_timeout(500)
        card=pg.locator('article, .catalog-tile-pf').filter(has=pg.get_by_text(name,exact=True)).first
        lab=pg.locator('label').filter(has_text='GenAIOps Helm Charts').first
        pg.mouse.move(5,5); boxes(pg,[lab,kw,card]); shot(pg,f'/tmp/shots/sj/ch4/{out}.png')
    b.close()
