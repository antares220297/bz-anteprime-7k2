import sys,json
from playwright.sync_api import sync_playwright
JS="""(idx)=>{const g=[...document.querySelectorAll('.main-nav details.bz-menu-group')][idx];const s=g.querySelector('.bz-menu-sub');const r=s.getBoundingClientRect();
const cols=[...s.querySelectorAll('.bz-menu-col')].map(c=>({x:Math.round(c.getBoundingClientRect().left),w:Math.round(c.getBoundingClientRect().width),h:Math.round(c.getBoundingClientRect().height),txt:[...c.querySelectorAll('.bz-menu-label, a')].map(a=>a.textContent.trim()).filter(Boolean).join(' | '),over:[...c.querySelectorAll('a,.bz-menu-label')].some(a=>a.scrollWidth>a.clientWidth+1)}));
const it=g.closest('.bz-menu-item').getBoundingClientRect();
return {left:Math.round(r.left),right:Math.round(r.right),w:Math.round(r.width),top:Math.round(r.top),bottom:Math.round(r.bottom),margin:Math.round(innerHeight-r.bottom),itemLeft:Math.round(it.left),cols}}"""
with sync_playwright() as p:
    b=p.chromium.launch()
    for W,H in [(1440,900),(1280,800)]:
        c=b.new_context(viewport={'width':W,'height':H})
        pg=c.new_page(); pg.goto('http://127.0.0.1:8767/mega.html', wait_until='networkidle'); pg.wait_for_timeout(1000)
        pg.evaluate("document.querySelectorAll('#shopify-privacy-banner, #shopify-pc__banner, [id*=privacy-banner]').forEach(e=>e.remove())")
        for idx,name in [(0,'pietre'),(1,'cura')]:
            pg.locator('.main-nav summary.bz-menu-top').nth(idx).click(); pg.wait_for_timeout(500)
            info=pg.evaluate(JS, idx)
            print(W,H,name,json.dumps(info,ensure_ascii=False))
            pg.screenshot(path=f'raw-{name}-{W}.png')
            pg.keyboard.press('Escape'); pg.wait_for_timeout(300)
        c.close()
    b.close()
