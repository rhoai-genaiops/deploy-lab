import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
Q='What is the total credits in Biotechnology program in Redwood Digital University?'
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(RHOAI+'gen-ai-studio/playground/user1-canopy'); pg.wait_for_load_state('load'); pg.wait_for_timeout(9000); dismiss(pg)
    nav=pg.locator('nav').first
    proj=pg.locator('main').get_by_role('button').filter(has_text='user1-canopy').first
    pg.mouse.move(5,5); boxes(pg,[Wide(nav.get_by_role('link',name='Playground').first,200),proj]); shot(pg,'/tmp/shots/sj/ch5/playground.png')
    box=pg.get_by_placeholder('Send a message...'); box.fill(Q); box.press('Enter'); pg.wait_for_timeout(15000)
    um=pg.locator('main').get_by_text(Q,exact=True).last; um.scroll_into_view_if_needed(); pg.evaluate("e=>e.scrollIntoView({block:'start'})", um.element_handle()); pg.wait_for_timeout(800); pg.mouse.move(5,5)
    boxes(pg,[um]); shot(pg,'/tmp/shots/sj/ch5/ask-question.png')
    pg.get_by_role('tab',name='RAG').first.click(); pg.wait_for_timeout(2000)
    pg.screenshot(path='/tmp/shots/sj/w-rag1.png'); print(pg.locator('main').inner_text()[-700:])
    b.close()
