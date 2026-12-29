import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
O='/tmp/shots/sj/ch12/'
with sync_playwright() as p:
    b,c,pg=start(p,1500,950)
    pg.goto(RHOAI+'gen-ai-studio/prompts?workspace=user1-toolings'); pg.wait_for_load_state('networkidle'); pg.wait_for_timeout(5000); dismiss(pg)
    print(pg.url); print([x.inner_text() for x in pg.locator('main button').all()][:15])
    pg.get_by_role('button',name='Create prompt').first.click(); pg.wait_for_timeout(2500)
    dlg=pg.locator('[role=dialog]').last
    dlg.locator('[id="mlflow.prompts.create.name"]').fill('socratic-tutor')
    t=dlg.locator('[id="mlflow.prompts.create.content"]'); t.fill("You are a Socratic tutor. Your role is to guide students to discover answers themselves through thoughtful questions rather than providing direct answers. Ask clarifying questions, prompt critical thinking, and help students explore different angles of their question.")
    cr=dlg.get_by_role('button',name='Create',exact=True)
    pg.mouse.move(5,5)
    boxes(pg,[pg.get_by_role('button',name='user1-toolings').first, dlg.locator('[id="mlflow.prompts.create.name"]'), t, cr])
    shot(pg,O+'socratic-tutor-prompt.png')
    cr.click(); pg.wait_for_timeout(4000); print(pg.url)
    b.close()
