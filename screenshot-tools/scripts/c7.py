import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(RHOAI+'gen-ai-studio/prompts?workspace=user1-canopy'); pg.wait_for_load_state('networkidle'); pg.wait_for_timeout(3500); dismiss(pg)
    pg.get_by_role('button',name='Or create a prompt manually').click(); pg.wait_for_timeout(2000)
    n=pg.locator('[id="mlflow.prompts.create.name"]'); n.fill('summarization')
    t=pg.locator('[id="mlflow.prompts.create.content"]'); t.fill('You are a helpful assistant who summarizes the given text.')
    m=pg.locator('[id="mlflow.prompts.create.commit_message"]'); m.fill('System Prompt for Canopy Summarization feature')
    pg.locator('h1, h2').filter(has_text='Create prompt').first.click()
    cr=pg.locator('.pf-v6-c-modal-box, [role=dialog]').last.get_by_role('button',name='Create',exact=True)
    boxes(pg,[n,t,m,cr])
    shot(pg,'/tmp/shots/sj/ch2/summarization-prompt-1.png')
    cr.click(); pg.wait_for_timeout(5000)
    print(pg.url); pg.screenshot(path='/tmp/shots/sj/w-detail.png')
    b.close()
