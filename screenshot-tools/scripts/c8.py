import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(RHOAI+'gen-ai-studio/prompts/prompts/summarization?workspace=user1-canopy&promptVersion=1'); pg.wait_for_load_state('networkidle'); pg.wait_for_timeout(4000); dismiss(pg)
    v=pg.get_by_text('Version 1',exact=True).first
    content=pg.get_by_text('You are a helpful assistant who summarizes the given text.',exact=True).first
    boxes(pg,[v, TextBox(content)])
    shot(pg,'/tmp/shots/sj/ch2/summarization-prompt-2.png')
    b.close()
