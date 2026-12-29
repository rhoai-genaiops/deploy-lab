import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(f'https://canopy-mcp-calendar-frontend-user1-canopy.{D}'); pg.wait_for_timeout(8000)
    pg.mouse.move(700,600); pg.mouse.wheel(0,560); pg.wait_for_timeout(1500); shot(pg,'ch8/calender-app.png'); b.close()
