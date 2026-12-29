import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(RHOAI+'develop-train/mlflow/experiments?workspace=user1-toolings'); pg.wait_for_load_state('load'); pg.wait_for_timeout(8000); dismiss(pg)
    nav=pg.locator('nav').first
    if not nav.get_by_role('link',name='Experiments').first.is_visible(): nav.get_by_text('Develop & train',exact=True).first.click(); pg.wait_for_timeout(600)
    pg.locator('main').get_by_role('link',name='summarization').first.click(); pg.wait_for_timeout(8000)
    mt=pg.get_by_text('Model training',exact=True).first
    pg.mouse.move(5,5); boxes(pg,[Wide(nav.get_by_role('link',name='Experiments').first,200),mt]); shot(pg,'ch6/model-training-tab.png')
    rl=pg.get_by_text('sneaky-tern-837',exact=True).first
    a=rl.bounding_box()
    class R:
        def bounding_box(s): return {'x':a['x']-4,'y':a['y']-8,'width':1150-a['x'],'height':a['height']+16}
    boxes(pg,[R()]); shot(pg,'ch6/training-run.png')
    rl.click(); pg.wait_for_timeout(7000)
    pg.get_by_role('tab',name='Model metrics').first.click() if pg.get_by_role('tab',name='Model metrics').count() else pg.get_by_text('Model metrics',exact=True).first.click()
    pg.wait_for_timeout(6000); pg.mouse.move(5,5)
    tab=pg.get_by_text('Model metrics',exact=True).first
    boxes(pg,[tab]); shot(pg,'ch6/model-metrics.png')
    b.close()
