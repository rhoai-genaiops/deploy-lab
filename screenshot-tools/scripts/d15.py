import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
P=RHOAI+'gen-ai-studio/prompts/prompts/summarization?workspace=user1-toolings&promptVersion=1'
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(P); pg.wait_for_load_state('networkidle'); pg.wait_for_timeout(4000); dismiss(pg)
    pg.get_by_text('Aliases:',exact=True).first.locator('xpath=following::button[1]').click(); pg.wait_for_timeout(1200)
    dlg=pg.locator('[role=dialog]').last; inp=dlg.locator('input').first; inp.click(); inp.press('Backspace'); pg.wait_for_timeout(400)
    dlg.get_by_role('button',name='Save aliases').click(); pg.wait_for_timeout(2500)
    pg.goto(P); pg.wait_for_load_state('networkidle'); pg.wait_for_timeout(4000)
    al=pg.get_by_text('Aliases:',exact=True).first; add=al.locator('xpath=following::button[normalize-space()="Add"][1]'); add.click(); pg.wait_for_timeout(1200)
    dlg=pg.locator('[role=dialog]').last; inp=dlg.locator('input').first; inp.fill('prod'); inp.press('Enter'); pg.wait_for_timeout(600)
    dlg.locator('h1, h2').first.click(); pg.wait_for_timeout(300)
    sv=dlg.get_by_role('button',name='Save aliases')
    boxes(pg,[Wide(dlg.locator('input').first,700), sv],pad=5); shot(pg,'/tmp/shots/sj/ch3/prompt-toolings-4.png')
    sv.click(); pg.wait_for_timeout(2500); print('alias chips:', pg.locator('main').inner_text().count('@ prod')+pg.locator('main').inner_text().count('prod'))
    b.close()
