import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p)
    pg.goto(RHOAI+'projects/user1-toolings?section=pipelines-projects'); pg.wait_for_load_state('load'); pg.wait_for_timeout(8000); dismiss(pg)
    nav=pg.locator('nav').first
    imp=pg.locator('main').get_by_role('button',name='Import pipeline').first
    pg.mouse.move(5,5); boxes(pg,[Wide(nav.get_by_role('link',name='Projects').first,200), pg.locator('main h1').first.get_by_text('user1-toolings',exact=True).first, pg.get_by_role('tab',name='Pipelines').first, imp]); shot(pg,'/tmp/shots/sj/ch5/import-pipeline.png')
    imp.click(); pg.wait_for_timeout(2500)
    d=pg.locator('[role=dialog]').last
    nm=d.locator('#pipeline-name'); nm.fill('document-ingestion')
    d.locator('input[type=file]').set_input_files('/tmp/shots/sj/rdu/document-intelligence-rag.yaml'); pg.wait_for_timeout(1500)
    fn=d.locator('#text-file-simple-filename'); ib=d.get_by_role('button',name='Import pipeline')
    boxes(pg,[nm,Wide(fn,400),ib]); shot(pg,'/tmp/shots/sj/ch5/imported-pipeline.png')
    ib.click(); pg.wait_for_timeout(6000); print(pg.url); pg.mouse.move(5,5)
    pg.screenshot(path='/tmp/shots/sj/w-pl.png'); print(pg.locator('main').inner_text()[:400])
    b.close()
