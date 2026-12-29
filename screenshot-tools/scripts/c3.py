import sys,time; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(RHOAI+'gen-ai-studio/playground/user1-canopy'); pg.wait_for_load_state('networkidle'); pg.wait_for_timeout(3000); dismiss(pg)
    pg.get_by_role('button',name='Create playground').click(); pg.wait_for_timeout(2500)
    m=pg.locator('.pf-v6-c-modal-box').first
    row=m.locator('tr').filter(has_text='Llama 3.2').first
    boxes(pg,[row, m.get_by_role('button',name='Create',exact=True)])
    shot(pg,'/tmp/shots/sj/ch2/genai-playground-2.png')
    m.get_by_role('button',name='Create',exact=True).click()
    for i in range(40):
        pg.wait_for_timeout(15000)
        txt=pg.locator('main').inner_text()
        if 'Send' in txt or pg.locator('textarea').count(): break
    pg.screenshot(path='/tmp/shots/sj/w-play-ready.png'); print('ready?', pg.locator('textarea').count(), pg.url)
    save(c); b.close()
