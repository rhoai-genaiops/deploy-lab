import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
R=RHOAI+'develop-train/pipelines/runs/user1-toolings/runs/64c044ea-1b38-4c2e-82dc-7a8860130440'
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(R); pg.wait_for_load_state('load'); pg.wait_for_timeout(9000); dismiss(pg)
    pg.mouse.move(5,5); shot(pg,'/tmp/shots/sj/ch5/rag9.png'); print(pg.locator('main').inner_text()[:300])
    b.close()
