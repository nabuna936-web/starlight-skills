"""Validate a browser test plan; optionally execute against an authorized target."""
from urllib.parse import urlsplit
from support import *

def validate(c,remote=False):
    url=text(c['url']);u=urlsplit(url)
    if u.scheme not in ('http','https') or not u.hostname or u.username or u.password:raise ValueError('Use an HTTP(S) URL without credentials')
    if not remote and u.hostname not in ('localhost','127.0.0.1','::1'):raise ValueError('Remote target requires --allow-remote and user authorization')
    steps=c['steps']
    if not isinstance(steps,list) or not 1<=len(steps)<=50:raise ValueError('Provide 1..50 steps')
    for s in steps:
        if s['action'] not in ('assert_text','assert_title','assert_role','fill','click'):raise ValueError('Unsupported browser step')
        if s['action'] in ('fill','click','assert_role'):text(s['role']);text(s['name'])
        if s['action'] in ('assert_text','assert_title','fill'):text(s['value'])
    return url,steps

def build(c,a):
    url,steps=validate(c,a.allow_remote)
    out=newdir(a.output);rows=[];errors=[]
    if a.run:
        from playwright.sync_api import sync_playwright,expect
        with sync_playwright() as p:
            browser=p.chromium.launch()
            page=browser.new_page(viewport={'width':1280,'height':800})
            page.on('pageerror',lambda err:errors.append(str(err)))
            try:
                page.goto(url,wait_until='domcontentloaded',timeout=15000)
                for i,s in enumerate(steps):
                    try:
                        action=s['action']
                        if action=='assert_text':expect(page.get_by_text(s['value'],exact=True)).to_be_visible(timeout=5000)
                        elif action=='assert_title':expect(page).to_have_title(s['value'],timeout=5000)
                        else:
                            target=page.get_by_role(s['role'],name=s['name'],exact=True)
                            if action=='fill':target.fill(s['value'])
                            elif action=='click':target.click()
                            else:expect(target).to_be_visible(timeout=5000)
                        rows.append([i+1,action,'passed'])
                    except Exception as exc:rows.append([i+1,s['action'],'failed']);errors.append(type(exc).__name__);break
                page.screenshot(path=str(out/'desktop.png'),full_page=True)
                page.set_viewport_size({'width':375,'height':812});page.screenshot(path=str(out/'mobile.png'),full_page=True)
            except Exception as exc:errors.append(type(exc).__name__)
            finally:browser.close()
    else:rows=[[i+1,s['action'],'not_run'] for i,s in enumerate(steps)]
    result={'executed':bool(a.run),'passed':bool(a.run) and len(rows)==len(steps) and all(r[2]=='passed' for r in rows) and not errors,'steps':rows,'errors':errors}
    dump(out/'report.json',result);report(out,'网页实测证据台',[('执行','已尝试' if a.run else '尚未运行'),('通过步骤',sum(r[2]=='passed' for r in rows))],['步骤','动作','结果'],rows,'未运行与失败分别记录；截图可能包含页面私人信息，请勿直接公开。')
    return result
def flags(p):p.add_argument('--run',action='store_true');p.add_argument('--allow-remote',action='store_true')
if __name__=='__main__':cli(build,flags)
