import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(RHOAI+'gen-ai-studio/prompts/prompts/summarization?workspace=user1-toolings&promptVersion=1'); pg.wait_for_load_state('networkidle'); pg.wait_for_timeout(4000); dismiss(pg)
    pg.get_by_text('Aliases:',exact=True).first.locator('xpath=following::button[1]').click(); pg.wait_for_timeout(1500)
    print(pg.locator('[role=dialog]').last.evaluate("d=>[...d.querySelectorAll('button')].map(b=>(b.getAttribute('aria-label')||'')+'|'+b.textContent.trim().slice(0,20))"))
    b.close()
