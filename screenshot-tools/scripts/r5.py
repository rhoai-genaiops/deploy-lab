import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
Q='What is the total credits in Biotechnology program in Redwood Digital University?'
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(RHOAI+'gen-ai-studio/playground/user1-canopy'); pg.wait_for_load_state('load'); pg.wait_for_timeout(9000); dismiss(pg)
    pg.get_by_role('tab',name='RAG').first.click(); pg.wait_for_timeout(1500)
    tg=pg.locator('#rag-toggle-switch'); tg.evaluate('e=>e.click()'); print('rag on', tg.is_checked()); pg.wait_for_timeout(1000)
    pg.get_by_label('File upload input').set_input_files('/tmp/shots/sj/rdu/biotechnology-syllabus-240-ects.pdf'); pg.wait_for_timeout(2500)
    d=pg.locator('[role=dialog]').last
    ml=Wide(d.get_by_text('Maximum chunk length').first,400); 
    class Chunk:
        def bounding_box(s):
            a=d.get_by_text('Maximum chunk length').first.bounding_box(); z=d.locator('input').nth(2).bounding_box() if d.locator('input').count()>2 else None
            ins=[i.bounding_box() for i in d.locator('input[type=text], input[type=number], input:not([type])').all() if i.bounding_box() and i.bounding_box()['y']>a['y']]
            last=ins[1] if len(ins)>1 else ins[-1]
            return {'x':last['x'],'y':a['y'],'width':last['width'],'height':last['y']+last['height']-a['y']}
    up=d.get_by_role('button',name='Upload',exact=True)
    pg.mouse.move(5,5); boxes(pg,[Chunk(),up]); shot(pg,'/tmp/shots/sj/ch5/upload-doc.png')
    up.click()
    for i in range(40):
        pg.wait_for_timeout(5000)
        t=pg.locator('main').inner_text()
        if '100%' in t or 'Uploaded' in t or 'uploaded' in t: break
    print('upload state:', [l for l in t.splitlines() if 'pdf' in l.lower() or '%' in l][:5])
    pg.wait_for_timeout(3000)
    box=pg.get_by_placeholder('Send a message...'); box.fill(Q); box.press('Enter'); pg.wait_for_timeout(20000)
    um=pg.locator('main').get_by_text(Q,exact=True).last; um.evaluate("e=>e.scrollIntoView({block:'start'})"); pg.wait_for_timeout(800); pg.mouse.move(5,5)
    pg.screenshot(path='/tmp/shots/sj/w-rag3.png'); print(pg.locator('main').inner_text()[-1200:-300])
    b.close()
