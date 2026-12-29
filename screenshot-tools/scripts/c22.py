import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p)
    pg.goto(RHOAI+'gen-ai-studio/prompts/prompts/summarization?workspace=user1-canopy&promptVersion=1'); pg.wait_for_load_state('networkidle'); pg.wait_for_timeout(4000); dismiss(pg)
    pg.get_by_role('button',name='Create prompt version').click(); pg.wait_for_timeout(2500)
    t=pg.locator('[id="mlflow.prompts.create.content"]'); t.fill('You are a helpful assistant who summarizes the given text. Always answer with bullet points.')
    cm=pg.locator('[id="mlflow.prompts.create.commit_message"]'); cm.fill('Summaries as bullet points')
    cr=pg.get_by_role('button',name='Create',exact=True).last
    pg.mouse.click(5,5) if False else None
    boxes(pg,[t,cm,cr])
    shot(pg,'/tmp/shots/sj/ch2/summarization-prompt-3.png')
    cr.click(); pg.wait_for_timeout(4000); print(pg.url)
    b.close()
