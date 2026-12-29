import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(RHOAI+'gen-ai-studio/prompts?workspace=user1-toolings'); pg.wait_for_load_state('load'); pg.wait_for_timeout(7000); dismiss(pg)
    pg.locator('main').get_by_role('link',name='summarization').first.click(); pg.wait_for_timeout(5000)
    pg.get_by_role('button',name='Create prompt version').click(); pg.wait_for_timeout(2000)
    pg.locator('[id="mlflow.prompts.create.content"]').fill('You are a helpful assistant who summarizes the given text and adds only one flower emoji at the end of each sentence.')
    pg.locator('[id="mlflow.prompts.create.commit_message"]').fill('Add a flower emoji')
    pg.get_by_role('button',name='Create',exact=True).last.click(); pg.wait_for_timeout(5000)
    print(pg.locator('main').inner_text()[:300]); b.close()
