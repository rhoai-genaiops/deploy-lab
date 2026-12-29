import re, sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(RHOAI+'gen-ai-studio/prompts?workspace=user1-toolings'); pg.wait_for_load_state('load'); pg.wait_for_timeout(7000); dismiss(pg)
    cb=pg.get_by_role('button',name=re.compile('Create prompt',re.I)).first; print(cb.inner_text()); cb.click(); pg.wait_for_timeout(2000)
    n=pg.locator('[id="mlflow.prompts.create.name"]'); n.fill('information-search')
    t=pg.locator('[id="mlflow.prompts.create.content"]'); t.fill('You are a helpful assistant specializing in document intelligence and academic content analysis.')
    m=pg.locator('[id="mlflow.prompts.create.commit_message"]'); m.fill('Information search prompt')
    cr=pg.get_by_role('button',name='Create',exact=True).last
    boxes(pg,[n,t,cr]); shot(pg,'/tmp/shots/sj/ch5/information-search-prompt-2.png')
    cr.click(); pg.wait_for_timeout(5000)
    al=pg.get_by_text('Aliases:',exact=True).first; add=al.locator('xpath=following::button[normalize-space()="Add"][1]'); add.click(); pg.wait_for_timeout(1500)
    dlg=pg.locator('[role=dialog]').last; inp=dlg.locator('input').first; inp.fill('prod'); inp.press('Enter'); pg.wait_for_timeout(800)
    dlg.get_by_role('button',name='Save aliases').click(); pg.wait_for_timeout(2500)
    print(pg.locator('main').inner_text()[:300])
    b.close()
