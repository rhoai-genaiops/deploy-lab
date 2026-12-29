import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
URLF=CONSOLE+'catalog/helm-install?chartName=canopy-ui&chartRepoName=canopy&chartURL=https%3A%2F%2Fgithub.com%2Frhoai-genaiops%2Ffrontend%2Freleases%2Fdownload%2Fcanopy-ui-0.0.15%2Fcanopy-ui-0.0.15.tgz&preselected-ns=user1-canopy&indexEntry=canopy-ui--canopy&chartRepositoryTitle=%5B%22Canopy+Helm+Charts%22%5D'
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(URLF); pg.wait_for_load_state('load'); pg.wait_for_timeout(7000)
    pg.get_by_role('button',name='Canopy UI Helm Chart Values Schema').click(); pg.wait_for_timeout(1000)
    mn=pg.locator('#root_MODEL_NAME'); pn=pg.locator('#root_MLFLOW_PROMPT_NAME'); le=pg.locator('#root_LLM_ENDPOINT')
    print('defaults', mn.input_value(), '|', pn.input_value(), '|', le.input_value())
    mn.fill('llama32'); pn.fill('summarization'); le.fill('https://llama32-ai501.<CLUSTER_DOMAIN>')
    grp=lambda l: l.locator('xpath=ancestor::div[contains(@class,"form-group") or contains(@class,"pf-v6-c-form__group")][1]')
    mn.scroll_into_view_if_needed(); pg.evaluate("window.scrollBy(0,-120)"); pg.wait_for_timeout(500)
    targets=[grp(mn),grp(pn),grp(le)]
    for t in targets: print(t.count(), t.bounding_box())
    pg.mouse.move(5,5); boxes(pg,targets)
    shot(pg,'/tmp/shots/sj/ch2/mlflow-helm-values.png')
    le.fill(f'https://llama32-ai501.{D}')
    pg.get_by_role('button',name='Create',exact=True).last.click(); pg.wait_for_timeout(8000); print(pg.url)
    b.close()
