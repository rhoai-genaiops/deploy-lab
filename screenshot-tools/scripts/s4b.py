import re, sys, subprocess, base64, os; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
env=dict(os.environ, KUBECONFIG='/tmp/sj-user1.kubeconfig')
g=lambda k: base64.b64decode(subprocess.check_output(['oc','get','secret','s4-credentials','-n','user1-toolings','-o',f'jsonpath={{.data.{k}}}'],env=env)).decode()
U=f"https://s4-user1-toolings.{D}"
with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':1500,'height':850},device_scale_factor=2,color_scheme='light',ignore_https_errors=True,locale='en-US'); pg=c.new_page()
    pg.goto(U); pg.wait_for_load_state('load'); pg.wait_for_timeout(4000)
    us=pg.locator('input:not([type=password])').first; pw=pg.locator('input[type=password]')
    us.fill('user1'); pw.fill('xxxxxxxxxx')
    btn=pg.get_by_role('button').filter(has_text=re.compile('log ?in|sign ?in',re.I)).first
    boxes(pg,[Wide(us,300),Wide(pw,300),btn]); shot(pg,'/tmp/shots/sj/ch5/s4-login.png')
    pw.fill(g('UI_PASSWORD')); btn.click(); pg.wait_for_timeout(5000)
    pg.goto(U+'/browse/documents'); pg.wait_for_timeout(5000)
    print([b.inner_text() for b in pg.locator('button').all() if 'pload' in b.inner_text()]); print(pg.evaluate("[...document.querySelectorAll('input[type=file]')].length"))
    acc=pg.get_by_role('button',name='Accept')
    if acc.count(): acc.first.click(); pg.wait_for_timeout(1000)
    bt=pg.locator('button').filter(has_text='Upload Single File').first; print('disabled',bt.is_disabled(),'visible',bt.is_visible()); pg.screenshot(path='/tmp/shots/sj/w-s4pre.png')
    bt.click(); pg.wait_for_timeout(1500)
    pg.locator('input[type=file]').first.set_input_files('/tmp/shots/sj/rdu/biotechnology-syllabus-240-ects.pdf'); pg.wait_for_timeout(2000)
    pg.screenshot(path='/tmp/shots/sj/w-s4up.png')
    d=pg.locator('[role=dialog]')
    if d.count():
        print(d.last.inner_text()[:300])
        btn=d.last.get_by_role('button').filter(has_text=re.compile('^Upload',re.I)).first
        if btn.count(): btn.click(); pg.wait_for_timeout(5000)
        cl=d.last.get_by_role('button',name=re.compile('close|done',re.I))
        if d.count() and cl.count(): cl.first.click(); pg.wait_for_timeout(1000)
    pg.goto(U+'/browse/documents'); pg.wait_for_timeout(5000); pg.mouse.move(5,5)
    nav=Wide(pg.get_by_role('link',name='Storage Browser').first,200)
    loc=pg.get_by_text('documents (S3)').first
    row=pg.locator('tr').filter(has_text='biotechnology').last
    boxes(pg,[nav,Wide(loc,150),row]); shot(pg,'/tmp/shots/sj/ch5/s4-documents.png')
    b.close()
