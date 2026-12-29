import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p)
    pg.goto(RHOAI+'gen-ai-studio/prompts/prompts/summarization?workspace=user1-canopy&promptVersion=1'); pg.wait_for_load_state('networkidle'); pg.wait_for_timeout(4000); dismiss(pg)
    pg.get_by_role('button',name='Create prompt version').click(); pg.wait_for_timeout(2500)
    pg.screenshot(path='/tmp/shots/sj/w-version.png')
    print([ (i.get_attribute('id'),i.get_attribute('placeholder')) for i in pg.locator('input, textarea').all()])
    print([x.inner_text()[:30] for x in pg.get_by_role('button').all() if x.inner_text().strip()][-5:])
    b.close()
