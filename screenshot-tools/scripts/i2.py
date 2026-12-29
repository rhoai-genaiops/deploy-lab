import re, sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(RHOAI+'gen-ai-studio/prompts?workspace=user1-toolings'); pg.wait_for_load_state('load'); pg.wait_for_timeout(7000); dismiss(pg)
    pg.locator('main').get_by_role('link',name='information-search').first.click(); pg.wait_for_timeout(5000)
    al=pg.get_by_text('Aliases:',exact=True).first
    ed=al.locator('xpath=following::button[1]'); ed.click(); pg.wait_for_timeout(1500)
    dlg=pg.locator('[role=dialog]').last
    rm=dlg.locator('button[aria-label*="emove" i], button[aria-label*="close" i]').first
    print(dlg.inner_text()[:200]); rm.click(); pg.wait_for_timeout(500)
    dlg.get_by_role('button',name='Save aliases').click(); pg.wait_for_timeout(3000)
    al=pg.get_by_text('Aliases:',exact=True).first; add=al.locator('xpath=following::button[normalize-space()="Add"][1]'); add.click(); pg.wait_for_timeout(1500)
    dlg=pg.locator('[role=dialog]').last; inp=dlg.locator('input').first; inp.fill('prod'); inp.press('Enter'); pg.wait_for_timeout(800)
    dlg.get_by_role('button',name='Save aliases').click(); pg.wait_for_timeout(2500)
    print(pg.locator('main').inner_text()[200:400])
    b.close()
