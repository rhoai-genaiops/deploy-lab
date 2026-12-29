import sys,re; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
O='/tmp/shots/sj/ch10/'
with sync_playwright() as p:
    b,c,pg=start(p,1500,950)
    pg.goto(CONSOLE+'helm-releases/ns/user1-canopy/canopy-backend/upgrade'); pg.wait_for_load_state('load'); pg.wait_for_timeout(9000)
    y=pg.locator('#form-radiobutton-editorType-yaml-field')
    if y.count(): y.check(); pg.wait_for_timeout(2000)
    v=pg.evaluate("window.monaco.editor.getModels()[0].getValue()")
    open('/tmp/shots/sj/ch10/backend-values.yaml','w').write(v); print(v[:1500])
    b.close()
