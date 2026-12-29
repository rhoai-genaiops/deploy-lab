import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
SNIP="""summarization:
  enabled: true
  model: llama32
  endpoint: 'https://llama-32-kserve-workload-svc.ai501.svc.cluster.local:8000/v1'
  mlflow_prompt_version: latest
  mlflow_prompt: summarization # 👈 your prompt registry entry
"""
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(CONSOLE+'catalog/ns/user1-canopy?catalogType=HelmChart'); pg.wait_for_load_state('load'); pg.wait_for_timeout(7000)
    pg.get_by_text('Canopy Helm Charts',exact=False).first.click(); pg.wait_for_timeout(2000)
    pg.locator('article, .catalog-tile-pf').filter(has_text='Canopy Backend').first.click(); pg.wait_for_timeout(2000)
    pg.get_by_role('link',name='Create').first.click() if pg.get_by_role('link',name='Create').count() else pg.get_by_role('button',name='Create').first.click()
    pg.wait_for_timeout(7000)
    print('version:', pg.locator('main').get_by_text('Provided by',exact=False).first.inner_text() if pg.locator('main').get_by_text('Provided by',exact=False).count() else '-')
    yv=pg.locator('#form-radiobutton-editorType-yaml-field'); yv.check(); pg.wait_for_timeout(2500)
    ed=pg.locator('.monaco-editor').first; ed.click()
    ok=pg.evaluate("(t)=>{const m=window.monaco; if(!m) return 'no monaco'; const eds=m.editor.getEditors? m.editor.getEditors():[]; if(eds.length){eds[0].setValue(t); return 'editor'} m.editor.getModels()[0].setValue(t); return 'model'}", SNIP); print('set via',ok)
    pg.wait_for_timeout(1500)
    pg.screenshot(path='/tmp/shots/sj/w-be-yaml.png')
    lab=pg.locator('label[for="form-radiobutton-editorType-yaml-field"]')
    boxes(pg,[lab, ed])
    shot(pg,'/tmp/shots/sj/ch3/canopy-be-values.png')
    pg.get_by_role('button',name='Create',exact=True).last.click(); pg.wait_for_timeout(8000); print(pg.url)
    b.close()
