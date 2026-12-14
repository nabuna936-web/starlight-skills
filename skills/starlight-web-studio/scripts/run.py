"""Build an accessible, self-contained landing page from an explicit brief."""
from html import escape as e
import re
from urllib.parse import urlsplit
from support import *

def build(c,a):
    title=text(c['title']);audience=text(c['audience']);goal=text(c['goal'])
    accent=c.get('accent','#127567')
    if not re.fullmatch(r'#[0-9a-fA-F]{6}',accent):raise ValueError('accent must be #RRGGBB')
    features=c['features']
    if not isinstance(features,list) or not 1<=len(features)<=12:raise ValueError('Provide 1..12 features')
    cards=''
    for i,f in enumerate(features):cards+=f'<article><span>0{i+1}</span><h2>{e(text(f["title"]))}</h2><p>{e(text(f["body"]))}</p></article>'
    contact=c.get('contact_url','#contact')
    if contact!='#contact' and (urlsplit(contact).scheme!='https' or not urlsplit(contact).netloc or urlsplit(contact).username):raise ValueError('contact_url must be public HTTPS or #contact')
    playful=c.get('theme','stellar')=='stellar'
    badge='✦ STARLIGHT / 星见' if playful else 'PROJECT BRIEF'
    out=newdir(a.output)
    html=f'''<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(title)}</title><style>
*{{box-sizing:border-box}}body{{margin:0;background:#f7f4eb;color:#202d41;font:17px/1.8 system-ui,sans-serif}}main{{max-width:1100px;margin:auto;padding:30px 24px}}nav{{display:flex;justify-content:space-between;border-bottom:2px solid #24354a;padding-bottom:20px}}a{{color:{accent}}}.hero{{padding:80px 0 55px;max-width:850px}}h1{{font-size:clamp(38px,7vw,80px);line-height:1.1;margin:15px 0}}.cards{{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:20px}}article{{border:2px solid #263550;background:white;padding:25px;border-radius:15px;box-shadow:5px 5px #c6e3d8}}article span{{color:{accent};font-weight:bold}}.button{{display:inline-block;background:#203d37;color:white;padding:12px 24px;border-radius:8px}}section{{margin-bottom:50px}}footer{{font-size:13px;border-top:1px solid #aab8b2;padding:25px 0}}:focus-visible{{outline:3px solid #a65d11;outline-offset:4px}}@media print{{.button{{display:none}}}}</style><main><nav><b>{badge}</b><a href="#features">查看功能</a></nav><section class="hero"><p>为 {e(audience)} 制作</p><h1>{e(title)}</h1><p>{e(goal)}</p><a class="button" href="{e(contact,quote=True)}">了解合作方式</a></section><section id="features" class="cards">{cards}</section><section id="contact"><h2>下一步</h2><p>{e(c.get('next_step','此页面为演示。请配置自己的公开联系入口后发布。'))}</p></section><footer><a href="https://github.com/nabuna936-web">欢迎自愿关注 nabuna936-web</a> · <a href="https://github.com/nabuna936-web/starlight-skills/issues/new?template=service.yml">咨询 Skill 定制</a> · 示例不代表真实客户成果</footer></main></html>'''
    put(out/'site.html',html);put(out/'DESIGN-BRIEF.md',f'# 设计依据\n\n受众：{audience}\n目标：{goal}\n主题：{c.get("theme","stellar")}\n\n检查 375px/1280px 布局、键盘焦点与真实联系入口后再发布。\n')
    report(out,'网页设计交付', [('功能卡',len(features)),('联系入口','演示锚点' if contact=='#contact' else '用户提供')],['项目','结果'],[['页面','site.html'],['设计依据','DESIGN-BRIEF.md']])
    return {'features':len(features),'site':'site.html','published':False}
if __name__=='__main__':cli(build)
