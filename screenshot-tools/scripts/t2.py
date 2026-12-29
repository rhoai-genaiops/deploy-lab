import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p)
    pg.goto(RHOAI+'projects/user1-toolings?section=pipelines-projects'); pg.wait_for_load_state('load'); pg.wait_for_timeout(8000); dismiss(pg)
    nav=pg.locator('nav').first
    boxes(pg,[Wide(nav.get_by_role('link',name='Projects').first,200), pg.locator('main h1').first, pg.get_by_role('tab',name='Pipelines').first]); shot(pg,'/tmp/shots/sj/ch4/dspa-ready.png')
    pg.goto(CONSOLE+'pipelines/ns/user1-toolings'); pg.wait_for_load_state('load'); pg.wait_for_timeout(8000)
    nav=pg.locator('nav').first
    nav.get_by_text('Pipelines',exact=True).first.click(); pg.wait_for_timeout(1000)
    print(nav.inner_text()[:400])
    sub=nav.get_by_role('link',name='Pipelines',exact=True).first
    grp=nav.locator('button').filter(has_text='Pipelines').first
    proj=pg.locator('button').filter(has_text='Project: user1-toolings').first
    row=pg.locator('main tr').filter(has_text='prompt-promotion-pipeline').first
    pg.mouse.move(5,5); boxes(pg,[grp,sub,proj,row]); shot(pg,'/tmp/shots/sj/ch4/prompt-promotion-pipeline.png')
    pg.locator('main').get_by_role('link',name='canopy-evals-pipeline').first.click(); pg.wait_for_timeout(6000); pg.mouse.move(5,5)
    boxes(pg,[grp,sub,proj]); shot(pg,'/tmp/shots/sj/ch4/tekton-pipeline.png')
    b.close()
