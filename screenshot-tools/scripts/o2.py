import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
Q1='vllm:generation_tokens_total{namespace="ai501"}'
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(CONSOLE+'dev-monitoring/ns/ai501/metrics'); pg.wait_for_load_state('load'); pg.wait_for_timeout(9000)
    print(pg.url); print(pg.locator('main').inner_text()[:200])
    nav=pg.locator('nav').first
    if not nav.get_by_role('link',name='Metrics').first.is_visible(): nav.get_by_text('Observe',exact=True).first.click(); pg.wait_for_timeout(800)
    pg.mouse.move(5,5); pg.screenshot(path='/tmp/shots/sj/w-m2.png')
    b.close()
