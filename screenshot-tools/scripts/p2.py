import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p)
    pg.goto(RHOAI+'develop-train/pipelines/definitions/user1-toolings'); pg.wait_for_load_state('load'); pg.wait_for_timeout(7000); dismiss(pg)
    pg.locator('main').get_by_role('link',name='document-ingestion').first.click(); pg.wait_for_timeout(5000)
    act=pg.get_by_role('button',name='Actions').first; act.click(); pg.wait_for_timeout(800)
    cr=pg.get_by_role('menuitem',name='Create run').first
    pg.mouse.move(5,5); boxes(pg,[act,cr]); shot(pg,'/tmp/shots/sj/ch5/doc-ingest-run.png')
    cr.click(); pg.wait_for_timeout(5000); print(pg.url)
    print(pg.locator('main').inner_text()[:1500])
    pg.screenshot(path='/tmp/shots/sj/w-run1.png',full_page=True)
    b.close()
