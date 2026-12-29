import re, sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(RHOAI+'observe-and-monitor/agent-traces?workspace=user1-test'); pg.wait_for_load_state('load'); pg.wait_for_timeout(7000); dismiss(pg)
    print(pg.locator('main').inner_text()[:400])
    pg.locator('main').get_by_text('information-search',exact=True).first.click(); pg.wait_for_timeout(5000)
    pg.locator('main').get_by_text('Traces',exact=True).first.click(); pg.wait_for_timeout(5000)
    pg.mouse.click(38,30); pg.wait_for_timeout(1200); pg.mouse.move(5,5)
    print(pg.url)
    m=Wide(pg.locator('main').get_by_text('Traces',exact=True).first,150)
    proj=pg.locator('main').get_by_text('user1-test').first
    row=pg.locator('main [role=row]').filter(has_text='total credits').first
    class Clip:
        def bounding_box(s):
            bb=row.bounding_box(); bb['width']=min(bb['width'],1488-bb['x']); return bb
    boxes(pg,[proj,m,Clip()]); shot(pg,'/tmp/shots/sj/ch5/information-search-traces.png')
    row.get_by_text('total credits',exact=False).first.click(); pg.wait_for_timeout(6000); pg.mouse.move(700,5)
    pg.get_by_text('Completions',exact=True).last.click(); pg.wait_for_timeout(3000); pg.mouse.move(700,5)
    pg.screenshot(path='/tmp/shots/sj/w-ist.png')
    b.close()
