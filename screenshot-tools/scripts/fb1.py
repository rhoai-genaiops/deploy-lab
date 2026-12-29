from lib import *
U=f"https://canopy-ui-user1-test.{D}/"
TXT="Collecting constant user feedback is one of the most reliable ways to make sure you're building the right thing and building it well. It helps you validate assumptions early, catch usability issues before they turn into costly rework, and prioritize improvements based on real-world needs instead of internal guesses."
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(U); pg.wait_for_timeout(8000)
    print(pg.locator('body').inner_text()[:600])
    pg.screenshot(path='ch6/dbg-canopy.png')
    for i,(good) in enumerate([False,True,False]):
        pg.locator('textarea').first.fill(TXT if i!=1 else "OpenShift AI lets teams build, train, serve and monitor models on a hybrid cloud platform. It integrates pipelines, model serving, and observability so data scientists and engineers can collaborate.")
        pg.get_by_role('button',name='Send 💬').click(); pg.wait_for_timeout(25000)
        pg.screenshot(path=f'ch6/dbg-canopy-{i}.png')
        txt=pg.locator('body').inner_text(); print('---',i, txt[-500:])
        btns=[x.inner_text() for x in pg.locator('button').all()]; print(btns)
        t=pg.locator('button').filter(has_text='👎' if not good else '👍').last
        if t.count(): t.click(); pg.wait_for_timeout(8000); print('after:', pg.locator('body').inner_text()[-200:])
        pg.screenshot(path=f'ch6/dbg-canopy-{i}b.png')
