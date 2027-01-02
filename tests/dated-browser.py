"""Actual upstream source-backed official demo; in-memory fictional vault shim, not real Obsidian."""
from pathlib import Path
from threading import Thread
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from functools import partial
from urllib.parse import urlsplit
from playwright.sync_api import sync_playwright
import sys,json,hashlib
root=Path(__file__).resolve().parents[1]
out=Path(sys.argv[2]);out.mkdir(exist_ok=False)
srv=ThreadingHTTPServer(('127.0.0.1',0),partial(SimpleHTTPRequestHandler,directory=str(root/'demo')))
t=Thread(target=srv.serve_forever,daemon=True);t.start();url=f'http://127.0.0.1:{srv.server_port}/';base=urlsplit(url)
sessions=[('20270104','0830','1000','Room A'),('20270105','1315','1445','Room B'),('20270107','0900','1200','Room C'),('20270108','1530','1630','Room A'),('20270112','0800','0930','Room B'),('20270114','1100','1230','Room C')]
def event(i,e,extra=()):
 d,a,b,r=e;return ['BEGIN:VEVENT','UID:fiction-'+str(i),'DTSTAMP:20270102T000000Z','SUMMARY:Fictional Clinical Rotation',f'DTSTART:{d}T{a}00',f'DTEND:{d}T{b}00','LOCATION:'+r,*extra,'END:VEVENT']
def ics(es):return ('\r\n'.join(['BEGIN:VCALENDAR','VERSION:2.0','PRODID:-//Fictional Test//EN',*sum(es,[]),'END:VCALENDAR'])+'\r\n').encode()
good=ics([event(i,e) for i,e in enumerate(sessions)]+[event(8,sessions[0],['RRULE:FREQ=WEEKLY'])])
bad=b'BEGIN:VCALENDAR\r\nBEGIN:VEVENT\r\n'
errors=[];blocked=[];checks={};shots=[]
target='Semester/wiki/Organic Chemistry/Organic Chemistry.md'
def shot(p,n):
 f=out/n;p.screenshot(path=str(f),full_page=True);shots.append({'name':n,'sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'bytes':f.stat().st_size})
def snap(p):return p.evaluate("()=>Object.fromEntries(Object.entries(files).filter(([k,v])=>v.fm).map(([k,v])=>[k,JSON.parse(JSON.stringify({fm:v.fm,content:v.content}))]))")
def modal(p):
 p.get_by_role('button',name='Add',exact=True).click()
 p.get_by_text('Add your whole timetable (paste · .ics)',exact=True).click()
 p.get_by_role('button',name='One-time .ics',exact=True).click()
 return p.locator('.ctt-modal.ctt-import')
def upload(m,raw,name='fictional.ics'):
 m.locator('.ctt-dated-file').set_input_files({'name':name,'mimeType':'text/calendar','buffer':raw})
def choose(m):m.get_by_role('combobox',name='Select an existing class').select_option(target)
def main():
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path=sys.argv[1],headless=True,chromium_sandbox=True)
  c=b.new_context(viewport={'width':1280,'height':900},service_workers='block')
  def guard(r):
   u=urlsplit(r.request.url)
   if u.scheme in ('data','blob','about') or (u.scheme,u.netloc)==(base.scheme,base.netloc):r.continue_()
   else:blocked.append((u.scheme,u.hostname));r.abort()
  c.route('**/*',guard);p=c.new_page();p.on('pageerror',lambda e:errors.append(str(e)[:250]));p.goto(url)
  original=snap(p);m=modal(p)
  # file first cannot commit to any implicitly selected class
  upload(m,good);m.get_by_text('1 unsupported events excluded.',exact=True).wait_for();assert m.locator('.ctt-dated-row').count()==6
  assert m.get_by_role('button',name='No sessions to add').is_disabled()
  checks['explicit_selection_before_write']=snap(p)==original
  choose(m);go=m.get_by_role('button',name='Add 6 sessions to selected class',exact=True);go.wait_for();assert go.is_enabled()
  checks['six_preview_and_unsupported_count']=m.locator('.ctt-dated-row').count()==6
  m.locator('.ctt-dated-skipped').click();assert m.locator('.ctt-dated-excluded').inner_text().endswith('20270104T083000');m.locator('.ctt-dated-skipped').click()
  assert m.locator('.ctt-dated-targetpath').inner_text()==target
  shot(p,'desktop-preview.png')
  # Invalid new file clears proposal before any write.
  upload(m,bad,'invalid.ics');m.get_by_text('Invalid file or import limit exceeded. Choose another file.',exact=True).wait_for()
  assert m.get_by_role('button',name='No sessions to add').is_disabled()
  checks['invalid_file_no_write']=snap(p)==original
  upload(m,good);go=m.get_by_role('button',name='Add 6 sessions to selected class',exact=True);go.wait_for();go.click()
  m.wait_for(state='detached');after=snap(p)
  changed=[k for k in original if original[k]!=after[k]];assert changed==[target],changed
  a=after[target];o=original[target]
  assert a.get('content')==o.get('content') and {k:v for k,v in a['fm'].items() if k!='schedule'}=={k:v for k,v in o['fm'].items() if k!='schedule'}
  assert a['fm']['schedule'][:len(o['fm']['schedule'])]==o['fm']['schedule']
  expected=[f'{d[:4]}-{d[4:6]}-{d[6:]} {x[:2]}:{x[2:]}-{y[:2]}:{y[2:]} @ {r}' for d,x,y,r in sessions]
  assert a['fm']['schedule'][-6:]==expected
  checks['target_only_raw_schedule_append_preserves_other_fields']=True
  p.wait_for_timeout(2200)
  m=modal(p);choose(m);upload(m,good);m.get_by_text('6 existing or duplicate sessions will not be added.',exact=True).wait_for(timeout=7000)
  assert m.get_by_role('button',name='No sessions to add').is_disabled();assert snap(p)==after
  checks['repeat_import_no_duplicate_write']=True
  m.get_by_role('button',name='Cancel',exact=True).click()
  # Actual narrow viewport and modal file picker/preview.
  p.set_viewport_size({'width':390,'height':844});m=modal(p)
  other='Semester/wiki/Statistics/Statistics.md'
  m.get_by_role('combobox',name='Select an existing class').select_option(other);upload(m,good)
  go=m.get_by_role('button',name='Add 6 sessions to selected class',exact=True);go.wait_for()
  geo=m.evaluate("""e=>{const outer=e.closest('.modal'),r=outer.getBoundingClientRect();const inside=[...e.querySelectorAll('.ctt-dated-target,.ctt-seg,.ctt-modal-buttons,.ctt-modal-buttons button')].every(n=>{const x=n.getBoundingClientRect();return x.left>=r.left-1&&x.right<=r.right+1});return {viewport:innerWidth,modal:r.width,left:r.left,right:r.right,innerContent:e.scrollWidth,innerClient:e.clientWidth,outerScroll:outer.scrollWidth,outerClient:outer.clientWidth,controlsInside:inside,document:document.documentElement.scrollWidth}}""")
  assert geo['left']>=0 and geo['right']<=geo['viewport']+1 and geo['outerScroll']<=geo['outerClient']+1 and geo['controlsInside'] and geo['document']<=geo['viewport']+1,geo
  shot(p,'mobile-preview.png')
  go.click();m.wait_for(state='detached');narrow=snap(p)
  assert [k for k in after if narrow[k]!=after[k]]==[other]
  assert narrow[other]['fm']['schedule'][-6:]==expected
  checks['actual_narrow_import_and_layout']=True
  # Simulate an independently modified synthetic vault property after the actual preview.
  p.set_viewport_size({'width':1280,'height':900});m=modal(p)
  third='Semester/wiki/Creative Writing/Creative Writing.md'
  m.get_by_role('combobox',name='Select an existing class').select_option(third);upload(m,good)
  go=m.get_by_role('button',name='Add 6 sessions to selected class',exact=True);go.wait_for()
  p.evaluate("key=>{files[key].fm.schedule.push('2027-01-21 14:00-15:00 @ Concurrent fictional edit')}",third)
  concurrent=snap(p);go.click();p.get_by_text('The class changed. Review again.',exact=False).wait_for(timeout=5000);m.get_by_role('button',name='Add 6 sessions to selected class',exact=True).wait_for()
  assert m.is_visible() and snap(p)==concurrent
  m.get_by_role('button',name='Cancel',exact=True).click()
  assert snap(p)==concurrent
  checks['stale_preview_rejected_and_cancel_no_write']=True
  # The real demo's own translation table and actual modal controls in four languages.
  for lang,label in [('ko','일회성 .ics'),('zh','单次 .ics'),('ja','単発 .ics'),('en','One-time .ics')]:
   # Harness-only locale setup: open real ImportModal then exercise visible control.
   p.evaluate("lang=>{LANG=lang;new ImportModal(plugin,{}).open()}",lang)
   mm=p.locator('.ctt-modal.ctt-import');mm.get_by_role('button',name=label,exact=True).click()
   assert mm.locator('.ctt-dated-target option').count()>=2
   assert mm.locator('.ctt-dated-target').get_attribute('aria-label')
   assert mm.locator('.ctt-dated-target').input_value()==''
   p.evaluate("()=>document.querySelector('.modal-container .ctt-modal-buttons button:last-child').click()")
   mm.wait_for(state='detached')
  checks['four_locale_visible_controls']=True
  assert all(checks.values()) and not blocked and not errors,(checks,blocked,errors)
  print(json.dumps({'checks':checks,'browser':b.version,'geometry':geo,'shots':shots,'external_requests_blocked':blocked,'page_errors':errors,'scope':'official source-backed demo with in-memory fictional Obsidian vault shim'},indent=2))
  c.close();b.close()
try:main()
finally:srv.shutdown();t.join(timeout=5);srv.server_close()
