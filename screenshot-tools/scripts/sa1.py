from lib import *
U=f"https://canopy-ui-user1-test.{D}/"
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(U); pg.wait_for_timeout(8000)
    pg.get_by_text('Student Assistant',exact=False).first.click(); pg.wait_for_timeout(4000)
    for q in ["I need help understanding quantum chromodynamics.","What lectures do I have?"]:
        ta=pg.locator('textarea').first; ta.fill(q)
        btn=pg.get_by_role('button').filter(has_text='Ask').first
        if btn.count(): btn.click()
        else: ta.press('Enter')
        pg.wait_for_timeout(60000)
        t=pg.locator('body').inner_text(); print('---',q,'\n', t[t.rfind(q):][:900])
    pg.screenshot(path='ch8/dbg-sa.png'); b.close()
