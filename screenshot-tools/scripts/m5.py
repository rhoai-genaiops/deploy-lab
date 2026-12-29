import sys,re; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
O='/tmp/shots/sj/ch11/'
with sync_playwright() as p:
    b,c,pg=start(p,1500,950)
    pg.goto(RHOAI+'maas/keys-and-subs'); pg.wait_for_load_state('load'); pg.wait_for_timeout(7000); dismiss(pg)
    pg.get_by_role('button',name='Create API key').click(); pg.wait_for_timeout(2500)
    dlg=pg.locator('[role=dialog]').last
    dlg.locator('#api-key-name').fill('canopy-experiments')
    dlg.get_by_role('button',name='Typeahead menu toggle').click(); pg.wait_for_timeout(1000)
    opts=pg.get_by_role('option'); print([o.inner_text() for o in opts.all()])
    opts.filter(has_text='Canopy').first.click(); pg.wait_for_timeout(800)
    dlg.get_by_role('button',name='On date').click(); pg.wait_for_timeout(800)
    pg.screenshot(path=O+'dbg-exp.png'); print('EXP', pg.evaluate("()=>[...document.querySelectorAll('[role=listbox] li,[role=menu] li,.pf-v6-c-menu__item')].map(e=>e.innerText)"))
    dlg.get_by_role('button',name='On date').click(); pg.wait_for_timeout(500)
    di=dlg.get_by_role('textbox',name='Date picker'); di.fill('2027-03-29'); di.press('Tab'); pg.wait_for_timeout(800)
    pg.mouse.move(5,5)
    cr=dlg.get_by_role('button',name='Create API key')
    boxes(pg,[dlg.locator('#api-key-name'), dlg.get_by_label('Type to filter'), di, cr])
    shot(pg,O+'maas-create-key.png')
    cr.click(); pg.wait_for_timeout(4000)
    d2=pg.locator('[role=dialog]').last; txt=d2.inner_text()
    m=re.search(r'sk-oai-[A-Za-z0-9_\-]+',txt) or None
    vals=[i.input_value() for i in d2.locator('input').all()]
    key=next((v for v in vals if v.startswith('sk-oai-')), m.group(0) if m else None)
    if key: open('/tmp/sj-maaskey','w').write(key)
    print('key saved', bool(key)); print(re.sub(r'sk-oai-[A-Za-z0-9_\-]+','sk-oai-***',txt)[:800])
    # mask
    pg.evaluate("""()=>{document.querySelectorAll('[role=dialog] input').forEach(i=>{if(i.value.startsWith('sk-oai-')){i.value='sk-oai-'+'•'.repeat(40)}});
      const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode()){if(/sk-oai-/.test(n.nodeValue))n.nodeValue=n.nodeValue.replace(/sk-oai-[A-Za-z0-9_\\-]+/g,'sk-oai-'+'•'.repeat(40))}}""")
    pg.mouse.move(5,5)
    cp=d2.locator('button[aria-label*="opy"]').first
    boxes(pg,[cp] if cp.count() else [d2])
    shot(pg,O+'maas-key-created.png')
    b.close()
