import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p)
    pg.goto(RHOAI+'develop-train/pipelines/definitions/user1-toolings'); pg.wait_for_load_state('load'); pg.wait_for_timeout(7000); dismiss(pg)
    pg.locator('main').get_by_role('link',name='document-ingestion').first.click(); pg.wait_for_timeout(5000)
    pg.get_by_role('button',name='Actions').first.click(); pg.wait_for_timeout(800); pg.get_by_role('menuitem',name='Create run').first.click(); pg.wait_for_timeout(5000)
    nm=pg.locator('#run-name'); nm.fill('Ingest biotechnology syllabus')
    mf=pg.locator('#mlflow-experiment-tracking-toggle'); print('mlflow checked', mf.is_checked() if mf.count() else 'n/a')
    pg.locator('#mlflow-new').check(); pg.wait_for_timeout(800)
    print(pg.evaluate("[...document.querySelectorAll('main input')].map(e=>[e.id,e.type,e.placeholder]).slice(0,8)"))
    ne=pg.locator('main input[type=text]').filter(has=pg.locator('xpath=self::*[not(@id="run-name")]')).nth(0)
    import re as _re
    cands=[e for e in pg.locator('main input[type=text]').all() if e.get_attribute('id') not in ('run-name',)]
    ne=cands[0]; print('exp input id', ne.get_attribute('id')); ne.fill('document-ingestion'); pg.wait_for_timeout(500)
    sec=pg.get_by_text('MLflow integration',exact=True).last
    sec.evaluate("e=>e.scrollIntoView({block:'start'})"); pg.wait_for_timeout(500); pg.mouse.move(5,5)
    class Sec:
        def bounding_box(s):
            a=pg.locator('#mlflow-experiment-tracking-toggle').bounding_box(); z=ne.bounding_box()
            return {'x':a['x']-4,'y':a['y']-4,'width':z['x']+z['width']-a['x']+8,'height':z['y']+z['height']-a['y']+8}
    boxes(pg,[Sec()]); shot(pg,'/tmp/shots/sj/ch5/mlflow-run-experiment.png')
    for lab,val in [('milvus_uri','http://milvus-test.user1-test.svc.cluster.local:19530'),('prod_milvus_uri','http://milvus-prod.user1-prod.svc.cluster.local:19530')]:
        e=pg.locator('#'+lab); print(lab,'was',e.input_value()); e.fill(val)
    for lab in ['chunk_size_tokens','docling_service','embedding_dimension','embedding_endpoint','embedding_model','processing_timeout','s3_bucket_name','s3_secret_name','test_vector_db_alias','vector_db_id']:
        e=pg.locator('#'+lab)
        try: print(lab,'=',e.first.input_value())
        except Exception: pass
    m1=Wide(pg.locator('#milvus_uri'),500); m2=Wide(pg.locator('#prod_milvus_uri'),500)
    pg.locator('#milvus_uri').evaluate("e=>e.scrollIntoView({block:'center'})"); pg.wait_for_timeout(500); pg.mouse.move(5,5)
    boxes(pg,[m1,m2]); shot(pg,'/tmp/shots/sj/ch5/milvus-uri.png')
    crb=pg.get_by_role('button',name='Create run').last; crb.click(); pg.wait_for_timeout(8000); print(pg.url)
    b.close()
