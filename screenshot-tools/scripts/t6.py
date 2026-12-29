import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p)
    pg.goto(RHOAI+'projects/user1-toolings?section=pipelines-projects'); pg.wait_for_load_state('load'); pg.wait_for_timeout(8000); dismiss(pg)
    nav=pg.locator('nav').first
    boxes(pg,[Wide(nav.get_by_role('link',name='Projects').first,200), TextBox(pg.locator('main h1').first), pg.get_by_role('tab',name='Pipelines').first]); shot(pg,'/tmp/shots/sj/ch4/dspa-ready.png')
    pg.goto(RHOAI+'observe-and-monitor/agent-traces?workspace=user1-toolings'); pg.wait_for_load_state('load'); pg.wait_for_timeout(7000); dismiss(pg)
    pg.locator('main').get_by_text('summarization',exact=True).first.click(); pg.wait_for_timeout(5000)
    pg.mouse.click(38,30); pg.wait_for_timeout(1200)
    pg.locator('main').get_by_text('Evaluation runs',exact=True).first.click(); pg.wait_for_timeout(6000); print(pg.url)
    rows=pg.locator('main [role=row], main tr'); print(rows.all_inner_texts()[:4])
    rows.nth(1).locator('a').first.click(); pg.wait_for_timeout(6000); pg.mouse.move(5,5)
    proj=pg.locator('main').get_by_text('user1-toolings').first
    m=Wide(pg.locator('main').get_by_text('Evaluation runs',exact=True).first,150)
    boxes(pg,[proj,m,rows.nth(1)]); shot(pg,'/tmp/shots/sj/ch4/eval-results.png')
    b.close()
