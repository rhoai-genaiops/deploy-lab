import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
def catalog(pg, name, out_card):
    pg.goto(CONSOLE+'catalog/ns/user1-canopy?catalogType=HelmChart'); pg.wait_for_load_state('load'); pg.wait_for_timeout(7000)
    pg.get_by_text('GenAIOps Helm Charts',exact=False).first.click(); pg.wait_for_timeout(2000)
    kw=pg.get_by_placeholder('Filter by keyword...'); kw.fill(name); pg.wait_for_timeout(2000)
    card=pg.locator('article, .catalog-tile-pf').filter(has=pg.get_by_text(name,exact=True)).first
    lab=pg.locator('label').filter(has_text='GenAIOps Helm Charts').first
    pg.mouse.move(5,5); boxes(pg,[lab,kw,card]); shot(pg,out_card)
    card.click(); pg.wait_for_timeout(2500)
    pg.get_by_role('link',name='Create').first.click() if pg.get_by_role('link',name='Create').count() else pg.get_by_role('button',name='Create').first.click()
    pg.wait_for_timeout(7000)
def form(pg,out):
    cr=pg.get_by_role('button',name='Create',exact=True).last
    nm=pg.locator('#form-input-releaseName-field')
    boxes(pg,[nm,cr]); shot(pg,out); print(nm.input_value())
    cr.click(); pg.wait_for_timeout(8000); print(pg.url)
with sync_playwright() as p:
    b,c,pg=start(p)
    catalog(pg,'S4','/tmp/shots/sj/ch4/s4-helm.png'); form(pg,'/tmp/shots/sj/ch4/s4-helm-2.png')
    catalog(pg,'Dspa','/tmp/shots/sj/ch4/dspa-helm-2.png')
    pg.screenshot(path='/tmp/shots/sj/w-dspaform.png'); print(pg.locator('main').inner_text()[:500])
    b.close()
