import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(CONSOLE+'k8s/cluster/projects'); pg.wait_for_load_state('load'); pg.wait_for_timeout(8000)
    try: pg.get_by_role('button',name='Skip tour').click(timeout=2000); pg.wait_for_timeout(1000)
    except Exception: pass
    pg.mouse.move(5,5)
    boxes(pg,[pg.get_by_role('link',name='user1-canopy').first])
    shot(pg,'/tmp/shots/sj/ch2/openshift-console.png',clip={'x':0,'y':0,'width':1500,'height':560})
    pg.goto(RHOAI+'gen-ai-studio/prompts/prompts/summarization?workspace=user1-canopy&promptVersion=1'); pg.wait_for_load_state('networkidle'); pg.wait_for_timeout(4000); dismiss(pg)
    pg.get_by_role('button',name='Create prompt version').click(); pg.wait_for_timeout(2000)
    t=pg.locator('textarea').last; t.fill('You are a helpful assistant who summarizes the given text. Always answer with bullet points.')
    cm=pg.locator('[id*="commit_message"]').last
    if cm.count(): cm.fill('Bullet points')
    dlg=pg.locator('[role=dialog]').last
    cr=dlg.get_by_role('button',name='Create',exact=True)
    pg.locator('[role=dialog] h1, [role=dialog] h2').first.click()
    boxes(pg,[t,cm,cr] if cm.count() else [t,cr])
    shot(pg,'/tmp/shots/sj/ch2/summarization-prompt-3.png')
    cr.click(); pg.wait_for_timeout(4000); print(pg.url)
    b.close()
