import sys,re; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
O='/tmp/shots/sj/ch10/'
NEW="""summarization:
  enabled: true
  endpoint: 'https://llama-32-fp8-kserve-workload-svc.ai501.svc.cluster.local:8000/v1'
  mlflow_prompt: summarization
  mlflow_prompt_version: latest
  model: llama32-fp8
  max_tokens: 2048
guardrails:
  enabled: true
  endpoint: http://canopy-guardrails/v1
  model: llama32-fp8
  config: canopy-guardrails
"""
with sync_playwright() as p:
    b,c,pg=start(p,1500,950)
    pg.goto(CONSOLE+'helm-releases/ns/user1-canopy/canopy-backend/upgrade'); pg.wait_for_load_state('load'); pg.wait_for_timeout(9000)
    y=pg.locator('#form-radiobutton-editorType-yaml-field')
    if y.count(): y.check(); pg.wait_for_timeout(2000)
    pg.evaluate("v=>window.monaco.editor.getModels()[0].setValue(v)",NEW); pg.wait_for_timeout(1500)
    lines=pg.locator('.view-lines .view-line')
    first=lines.nth(0).bounding_box(); last=lines.nth(11).bounding_box()
    class R:
        def bounding_box(s): return {'x':first['x'],'y':first['y'],'width':560,'height':last['y']+last['height']-first['y']}
    up=pg.get_by_role('button',name='Upgrade',exact=True)
    pg.mouse.move(5,5)
    boxes(pg,[pg.locator('label[for="form-radiobutton-editorType-yaml-field"]'),R(),up])
    shot(pg,O+'fp8-backend-upgrade2.png')
    b.close()
