import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(RHOAI+'gen-ai-studio/prompts?workspace=user1-toolings'); pg.wait_for_load_state('load'); pg.wait_for_timeout(7000); dismiss(pg)
    pg.locator('main').get_by_role('link',name='summarization').first.click(); pg.wait_for_timeout(5000)
    nav=pg.locator('nav').first
    cpv=pg.get_by_role('button',name='Create prompt version')
    pg.mouse.move(5,5); boxes(pg,[Wide(nav.get_by_role('link',name='Prompts').first,200),cpv]); shot(pg,'/tmp/shots/sj/ch4/new-prompt-toolings.png')
    cpv.click(); pg.wait_for_timeout(2000)
    print(pg.locator('[role=dialog]').last.inner_text()[:600]); print([e.get_attribute('id') for e in pg.locator('[role=dialog] textarea, [role=dialog] input').all()])
    pg.screenshot(path='/tmp/shots/sj/w-cpv.png'); b.close()
