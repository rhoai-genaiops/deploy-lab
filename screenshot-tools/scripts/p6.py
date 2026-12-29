import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(RHOAI+'develop-train/pipelines/runs/user1-toolings'); pg.wait_for_load_state('load'); pg.wait_for_timeout(8000); dismiss(pg)
    nav=pg.locator('nav').first; runs=Wide(nav.get_by_role('link',name='Runs',exact=True).first,200)
    proj=pg.locator('main').get_by_role('button').filter(has_text='user1-toolings').first
    print(pg.locator('main tbody').first.inner_text()[:600])
    row=pg.locator('main tbody tr').first
    pg.mouse.move(5,5); boxes(pg,[runs,proj,row]); shot(pg,'/tmp/shots/sj/ch5/rag-kfp-pipelinerun.png')
    b.close()
