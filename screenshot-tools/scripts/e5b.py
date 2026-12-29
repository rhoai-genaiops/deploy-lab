import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(CONSOLE+'k8s/ns/user1-toolings/tekton.dev~v1~Pipeline/canopy-doc-ingestion-pipeline/Runs'); pg.wait_for_load_state('load'); pg.wait_for_timeout(8000)
    print(pg.url)
    nav=pg.locator('nav').first
    if not nav.get_by_role('link',name='Tasks').first.is_visible(): nav.get_by_text('Pipelines',exact=True).first.click(); pg.wait_for_timeout(800)
    tab=pg.get_by_role('tab',name='PipelineRuns').first if pg.get_by_role('tab',name='PipelineRuns').count() else pg.locator('main').get_by_text('PipelineRuns',exact=True).first
    proj=pg.locator('button').filter(has_text='Project: user1-toolings').first
    row=pg.locator('main tr').filter(has_text='canopy-doc-ingestion-pipeline-').first
    pg.mouse.move(5,5); boxes(pg,[proj,tab,row]); shot(pg,'/tmp/shots/sj/ch5/rag-tekton-pipeline.png')
    b.close()
