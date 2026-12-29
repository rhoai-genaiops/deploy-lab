import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
Q='What is the total credits in Biotechnology program in Redwood Digital University?'
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(RHOAI+'gen-ai-studio/playground/user1-canopy'); pg.wait_for_load_state('load'); pg.wait_for_timeout(9000); dismiss(pg)
    nav=pg.locator('nav').first
    proj=pg.locator('main').get_by_role('button').filter(has_text='user1-canopy').first
    pg.mouse.move(5,5); boxes(pg,[Wide(nav.get_by_role('link',name='Playground').first,200),proj]); shot(pg,'/tmp/shots/sj/ch5/playground.png')
    box=pg.get_by_placeholder('Send a message...'); box.fill(Q); box.press('Enter'); pg.wait_for_timeout(15000); pg.mouse.move(5,5)
    pg.screenshot(path='/tmp/shots/sj/w-pg2.png')
    print(pg.locator('main').inner_text()[-900:])
    b.close()
