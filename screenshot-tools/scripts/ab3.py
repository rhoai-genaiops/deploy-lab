from lib import *
U=f"https://canopy-ui-user1-test.{D}/"
TXT="Collecting constant user feedback is one of the most reliable ways to make sure you're building the right thing and building it well. It helps you validate assumptions early, catch usability issues before they turn into costly rework, and prioritize improvements based on real-world needs instead of internal guesses. A steady feedback loop also builds trust."
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(U); pg.wait_for_timeout(8000)
    for i,pick in enumerate(['A is better','B is better']):
        pg.locator('textarea').first.fill(TXT)
        btn=pg.get_by_role('button').filter(has_text='Send').first
        if not btn.count(): btn=pg.get_by_role('button').filter(has_text='Summar').first
        btn.click(); pg.wait_for_timeout(35000)
        pg.screenshot(path=f'ch6/dbg-ab-{i}.png')
        print('---',i,[x.inner_text() for x in pg.locator('button').all()])
        t=pg.get_by_role('button').filter(has_text=pick).last
        if t.count(): t.click(); pg.wait_for_timeout(8000); print('after', pg.locator('body').inner_text()[-200:])
        pg.get_by_role('button').filter(has_text='Clear Chat').first.click(); pg.wait_for_timeout(3000)
