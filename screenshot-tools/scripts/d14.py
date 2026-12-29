import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(RHOAI+'gen-ai-studio/prompts/prompts/summarization?workspace=user1-toolings&promptVersion=1'); pg.wait_for_load_state('networkidle'); pg.wait_for_timeout(4000); dismiss(pg)
    al=pg.get_by_text('Aliases:',exact=True).first
    pen=al.locator('xpath=following::button[1]'); pen.click(); pg.wait_for_timeout(1500)
    dlg=pg.locator('[role=dialog]').last
    inp=dlg.locator('input').first; inp.click(); inp.press('Backspace'); pg.wait_for_timeout(500)
    print('chips after backspace:', dlg.inner_text().count('prod'))
    inp.fill('prod'); inp.press('Enter'); pg.wait_for_timeout(600)
    dlg.locator('h1, h2').first.click(); pg.wait_for_timeout(300)
    grp=Wide(dlg.locator('input').first, 700)
    boxes(pg,[grp, dlg.get_by_role('button',name='Save aliases')],pad=5)
    shot(pg,'/tmp/shots/sj/ch3/prompt-toolings-4.png')
    dlg.get_by_role('button',name='Cancel').click(); b.close()
