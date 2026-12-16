"""Check trusted standalone demos offline. Requires Python Playwright and a browser."""
import argparse,html,json
from tempfile import TemporaryDirectory
from pathlib import Path
from playwright.sync_api import sync_playwright
def test(path,channel=None):
 results=[]
 with sync_playwright() as pw:
  br=pw.chromium.launch(channel=channel)
  try:
   for w,h,m in [(320,640,'no-preference'),(390,800,'reduce'),(1440,900,'no-preference')]:
    p=br.new_page(viewport=dict(width=w,height=h),reduced_motion=m,has_touch=w<500)
    p.set_default_timeout(2800)
    errors=[]
    p.on('pageerror',lambda e: errors.append(type(e).__name__))
    with TemporaryDirectory() as tmp:
     testfile=Path(tmp)/'demo.html'
     testfile.write_text('<body style="margin:0"><iframe sandbox="allow-scripts" style="border:0;width:100vw;height:100dvh" srcdoc="'+html.escape(path.read_text())+'"></iframe>')
     p.route('**/*',lambda r:r.continue_() if r.request.url==testfile.as_uri() else r.abort())
     p.goto(testfile.as_uri())
    f=p.frames[-1]
    f.locator('body').wait_for()
    f.evaluate('document.fonts.ready')
    p.wait_for_timeout(120)
    state=f.evaluate("""() => {
      const shown = [...document.querySelectorAll('button,a[href],input,select,textarea')].filter(e => e.getClientRects().length)
      return {scroll:document.documentElement.scrollWidth,controls:shown.length,
      outside:shown.filter(e=>{let b=e.getBoundingClientRect();return b.left < -1 || b.right>innerWidth+1}).length,
      unlabeled:shown.filter(e=>!e.innerText?.trim()&&!e.labels?.length&&!e.getAttribute('aria-label')&&!e.getAttribute('aria-labelledby')&&!e.title&&!e.querySelector('img[alt]')).length}
    }""")
    p.keyboard.press('Tab')
    results.append(dict(width=w,errors=errors,**state))
    p.close()
  finally:br.close()
 return results
if __name__=='__main__':
 parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('html',type=Path);parser.add_argument('--channel')
 args=parser.parse_args();rows=test(args.html,args.channel);print(json.dumps(rows,indent=2))
 raise SystemExit(int(any(r['scroll']>r['width']+1 or r['outside'] or r['errors'] or r['unlabeled'] for r in rows)))
