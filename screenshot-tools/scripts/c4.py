import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(RHOAI+'gen-ai-studio/playground/user1-canopy'); pg.wait_for_load_state('networkidle'); pg.wait_for_timeout(4000); dismiss(pg)
    ta=pg.get_by_placeholder('Send a message...'); ta.fill('hello 👋'); ta.press('Enter')
    pg.wait_for_timeout(15000)
    pg.mouse.move(10,10)
    shot(pg,'/tmp/shots/sj/ch2/genai-playground-3.png')
    save(c); b.close()
