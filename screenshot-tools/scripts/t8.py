import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(CONSOLE+'k8s/ns/user1-toolings/tekton.dev~v1~PipelineRun/prompt-promotion-p7n2w/logs'); pg.wait_for_load_state('load'); pg.wait_for_timeout(10000)
    nav=pg.locator('nav').first
    t=pg.locator('main').get_by_text('update-prod-prompt').first
    if t.count(): t.click(); pg.wait_for_timeout(4000)
    pg.mouse.move(5,5); pg.screenshot(path='/tmp/shots/sj/w-ppr.png'); print(pg.url)
    b.close()
