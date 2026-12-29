import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(CONSOLE+'k8s/ns/user1-toolings/tekton.dev~v1~Pipeline/canopy-evals-pipeline'); pg.wait_for_load_state('load'); pg.wait_for_timeout(9000)
    nav=pg.locator('nav').first
    if not nav.get_by_role('link',name='Pipelines').first.is_visible(): nav.get_by_text('Pipelines',exact=True).first.click(); pg.wait_for_timeout(800)
    node=pg.locator('[data-id="tool-unit-tests"], g').filter(has_text='tool-unit-tests').last
    t=pg.get_by_text('tool-unit-tests',exact=True).first
    proj=pg.locator('button').filter(has_text='Project: user1-toolings').first
    pg.mouse.move(5,5); boxes(pg,[proj,nav.get_by_role('link',name='Pipelines').first,t],pad=10); shot(pg,'ch8/unit-test-step.png')
    b.close()
