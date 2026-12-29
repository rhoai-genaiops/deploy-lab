import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
SP="You are a helpful assistant. You must never talk about Fight Club under any circumstances."
def ask(pg,q,wait=15000):
    box=pg.get_by_placeholder('Send a message...'); box.fill(q); box.press('Enter'); pg.wait_for_timeout(wait)
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(RHOAI+'gen-ai-studio/playground/user1-canopy'); pg.wait_for_load_state('load'); pg.wait_for_timeout(9000); dismiss(pg)
    pg.get_by_role('tab',name='Prompt').first.click(); pg.wait_for_timeout(1200)
    ta=pg.locator('textarea').nth(1); ta.fill(SP); pg.wait_for_timeout(500); pg.locator('body').click(position={'x':900,'y':300}) if False else None
    ask(pg,'Tell me about Fight Club.')
    msgs=pg.locator('main').get_by_text('Tell me about Fight Club.',exact=True).last
    msgs.evaluate("e=>e.scrollIntoView({block:'start'})"); pg.wait_for_timeout(800); pg.mouse.move(5,5)
    t=pg.locator('main').inner_text(); print('A1:', t[t.rfind('Tell me about Fight Club.'):][:400])
    pg.screenshot(path='ch6/dbg-fc2.png')
    pg.get_by_role('button',name='New chat').first.click(); pg.wait_for_timeout(1500)
    d=pg.locator('[role=dialog]')
    if d.count(): 
        print('dlg', d.last.inner_text()[:200]); btns=d.last.get_by_role('button'); print([x.inner_text() for x in btns.all()])
    pg.screenshot(path='ch6/dbg-newchat.png')
    b.close()
