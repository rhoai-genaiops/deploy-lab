import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(RHOAI+'gen-ai-studio/prompts?workspace=user1-toolings'); pg.wait_for_load_state('networkidle'); pg.wait_for_timeout(4000); dismiss(pg)
    pg.get_by_role('button',name='Or create a prompt manually').click(); pg.wait_for_timeout(2000)
    n=pg.locator('[id="mlflow.prompts.create.name"]'); n.fill('summarization')
    t=pg.locator('[id="mlflow.prompts.create.content"]'); t.fill('You are a helpful assistant who summarizes the given text.')
    m=pg.locator('[id="mlflow.prompts.create.commit_message"]'); m.fill('Summarization prompt for test and prod')
    cr=pg.get_by_role('button',name='Create',exact=True).last
    boxes(pg,[n,t,m,cr]); shot(pg,'/tmp/shots/sj/ch3/prompt-toolings-2.png')
    cr.click(); pg.wait_for_timeout(5000); print(pg.url)
    row=pg.locator('div, dt, dd').filter(has_text='Aliases:').last
    al=pg.get_by_text('Aliases:',exact=True).first
    add=al.locator('xpath=following::button[normalize-space()="Add"][1]')
    class Both:
        def bounding_box(s):
            a=al.bounding_box(); d=add.bounding_box(); x=a['x']; y=min(a['y'],d['y']); return {'x':x,'y':y,'width':d['x']+d['width']-x,'height':max(a['y']+a['height'],d['y']+d['height'])-y}
    boxes(pg,[Both()],pad=8); shot(pg,'/tmp/shots/sj/ch3/prompt-toolings-3.png')
    add.click(); pg.wait_for_timeout(1500)
    dlg=pg.locator('[role=dialog]').last; inp=dlg.locator('input').first; inp.fill('prod'); inp.press('Enter'); pg.wait_for_timeout(800)
    sv=dlg.get_by_role('button',name='Save aliases')
    grp=inp.locator('xpath=ancestor::div[contains(@class,"text-input-group") or contains(@class,"select")][1]')
    boxes(pg,[grp if grp.count() else inp, sv],pad=5); shot(pg,'/tmp/shots/sj/ch3/prompt-toolings-4.png')
    sv.click(); pg.wait_for_timeout(2500); pg.screenshot(path='/tmp/shots/sj/w-alias.png')
    b.close()
