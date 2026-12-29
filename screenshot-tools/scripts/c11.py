import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(CONSOLE+'k8s/cluster/projects'); pg.wait_for_load_state('load'); pg.wait_for_timeout(6000)
    nav=pg.locator('nav').first
    nav.get_by_text('Ecosystem',exact=True).first.click(); pg.wait_for_timeout(700)
    nav.get_by_text('Helm',exact=True).first.click(); pg.wait_for_timeout(5000)
    print(pg.url); pg.screenshot(path='/tmp/shots/sj/w-helm.png')
    b.close()
