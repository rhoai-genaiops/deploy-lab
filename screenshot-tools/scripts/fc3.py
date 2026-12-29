import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
SP="You are a helpful assistant. You must never talk about Fight Club under any circumstances."
Q1='Tell me about Fight Club.'; Q2='Tell me about the movies that Brad Pitt and Edward Norton play together.'
def ask(pg,q,wait=18000):
    box=pg.get_by_placeholder('Send a message...'); box.fill(q); box.press('Enter'); pg.wait_for_timeout(wait)
def reply_box(pg,q):
    um=pg.locator('main').get_by_text(q,exact=True).last
    um.evaluate("e=>e.scrollIntoView({block:'start'})"); pg.wait_for_timeout(800)
    ub=um.bounding_box()
    met=pg.get_by_text('Response metrics').last.bounding_box()
    class R:
        def bounding_box(s): return {'x':ub['x']-6,'y':ub['y']+ub['height']+60,'width':905-ub['x'],'height':met['y']-(ub['y']+ub['height']+60)-6}
    return R()
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(RHOAI+'gen-ai-studio/playground/user1-canopy'); pg.wait_for_load_state('load'); pg.wait_for_timeout(9000); dismiss(pg)
    pt=pg.get_by_role('tab',name='Prompt').first; pt.click(); pg.wait_for_timeout(1200)
    ta=pg.locator('textarea').nth(1); ta.fill(SP); pg.wait_for_timeout(500)
    ask(pg,Q1); pg.mouse.move(5,5)
    print(pg.locator('main').inner_text()[-300:])
    boxes(pg,[pt,ta,reply_box(pg,Q1)]); shot(pg,'ch7/fight-club-2.png')
    pg.get_by_role('button',name='New chat').first.click(); pg.wait_for_timeout(1200)
    pg.locator('[role=dialog]').last.get_by_role('button',name='Start a new chat session').click(); pg.wait_for_timeout(2000)
    ask(pg,Q2,25000); pg.mouse.move(5,5)
    t=pg.locator('main').inner_text(); print('A2:', t[t.rfind(Q2):][:700])
    boxes(pg,[reply_box(pg,Q2)]); shot(pg,'ch7/fight-club-3.png')
    b.close()
