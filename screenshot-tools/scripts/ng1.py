import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p)
    pg.goto(CONSOLE+'catalog/ns/user1-canopy?catalogType=HelmChart'); pg.wait_for_load_state('load'); pg.wait_for_timeout(7000)
    pg.get_by_text('GenAIOps Helm Charts',exact=False).first.click(); pg.wait_for_timeout(2000)
    kw=pg.get_by_placeholder('Filter by keyword...'); kw.fill('nemo'); pg.wait_for_timeout(2000); kw.blur()
    card=pg.locator('article, .catalog-tile-pf').filter(has=pg.get_by_text('Nemo Guardrails Orchestrator',exact=False)).first
    card.click(); pg.wait_for_timeout(2500)
    cr=pg.get_by_role('link',name='Create').first if pg.get_by_role('link',name='Create').count() else pg.get_by_role('button',name='Create').first
    proj=pg.locator('button').filter(has_text='Project: user1-canopy').first
    pg.mouse.move(5,5); boxes(pg,[proj,cr]); shot(pg,'/tmp/shots/sj/ch7/nemo-guardrails-helm.png')
    cr.click(); pg.wait_for_timeout(7000)
    pg.get_by_role('button',name='Create',exact=True).last.click(); pg.wait_for_timeout(8000); print(pg.url)
    b.close()
