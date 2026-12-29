import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
Q=['vllm:generation_tokens_total{namespace="ai501"}','rate(vllm:request_success_total{namespace="ai501"}[5m])']
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(CONSOLE+'dev-monitoring/ns/ai501/metrics'); pg.wait_for_load_state('load'); pg.wait_for_timeout(9000)
    nav=pg.locator('nav').first
    if not nav.get_by_role('link',name='Metrics').first.is_visible(): nav.get_by_text('Observe',exact=True).first.click(); pg.wait_for_timeout(800)
    obs=nav.locator('button').filter(has_text='Observe').first; met=nav.get_by_role('link',name='Metrics').first
    proj=pg.locator('button').filter(has_text='Project: ai501').first
    pg.mouse.move(5,5); boxes(pg,[obs,met,proj]); shot(pg,'/tmp/shots/sj/ch6/ai501-metrics.png')
    for i,q in enumerate(Q):
        ex=pg.locator('.cm-content, [contenteditable=true]').first
        ex.click(); pg.keyboard.press('Meta+A'); pg.keyboard.press('Backspace'); ex.type(q); pg.keyboard.press('Escape')
        pg.get_by_role('button',name='Run queries').click(); pg.wait_for_timeout(6000); pg.mouse.move(5,5)
        print(i, pg.locator('main').inner_text()[-300:].replace('\n',' | '))
        boxes(pg,[Wide(ex,600)]); shot(pg,f'/tmp/shots/sj/ch6/obs{i+1}.png')
    b.close()
