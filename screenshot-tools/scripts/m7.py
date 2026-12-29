import sys,re; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
O='/tmp/shots/sj/ch11/'
D="apps.ocp.sjwz6.sandbox5492.opentlc.com"
with sync_playwright() as p:
    b,c,pg=start(p,1500,950)
    pg.goto(CONSOLE+'helm-releases/ns/user1-canopy/nemo-guardrails-orchestrator/upgrade'); pg.wait_for_load_state('load'); pg.wait_for_timeout(9000)
    y=pg.locator('#form-radiobutton-editorType-yaml-field')
    if y.count(): y.check(); pg.wait_for_timeout(2000)
    v=pg.evaluate("window.monaco.editor.getModels()[0].getValue()"); print(v)
    v=re.sub(r"  name: ['\"]{2}",'  name: canopy-maas-key',v)
    v=re.sub(r'llm:\n  baseUrl: [^\n]*\n  model: [^\n]*', 'llm:\n  baseUrl: "https://maas.%s/v1"\n  model: publishers/ai501/models/llama32-fp8'%D, v)
    pg.evaluate("v=>window.monaco.editor.getModels()[0].setValue(v)",v); pg.wait_for_timeout(1500)
    print('NEW');print(v)
    lines=pg.locator('.view-lines .view-line')
    n=lines.count()
    def lb(txt):
        for i in range(n):
            if lines.nth(i).inner_text().strip().startswith(txt): return lines.nth(i)
    a=lb('apiKeySecret'); l=lb('llm:')
    class R:
        def __init__(s,first,cnt): s.f=first; s.c=cnt
        def bounding_box(s):
            f=s.f.bounding_box(); return {'x':f['x'],'y':f['y'],'width':600,'height':f['height']*s.c}
    up=pg.get_by_role('button',name='Upgrade',exact=True)
    pg.mouse.move(5,5)
    boxes(pg,[R(a,3),R(l,3),up])
    shot(pg,O+'maas-nemo-upgrade.png')
    up.click(); pg.wait_for_timeout(8000); print(pg.url)
    b.close()
