"""Shared original report primitives, copied into each standalone Skill."""
import argparse, json, re
from pathlib import Path
from html import escape

def load(path):
    p=Path(path)
    if p.stat().st_size>5_000_000:raise ValueError('Input exceeds 5 MB')
    data=json.loads(p.read_text(encoding='utf-8-sig'))
    if not isinstance(data,dict):raise ValueError('Input must be a JSON object')
    return data

def text(value, field='text'):
    if not isinstance(value,str) or not value.strip() or len(value)>10000:raise ValueError(field+' must be nonempty text, <=10000 characters')
    return value.strip()

def identifier(value):
    if not isinstance(value,str) or not re.fullmatch(r'[a-zA-Z0-9][a-zA-Z0-9_-]{0,60}',value):raise ValueError('Unsafe identifier')
    return value

def newdir(path):
    p=Path(path);p.mkdir(parents=True,exist_ok=False);return p

def put(path,content):Path(path).write_bytes(content.encode('utf-8'))

def dump(path,obj):put(path,json.dumps(obj,ensure_ascii=False,indent=2)+'\n')

def report(out,title,cards,headers,rows,note='合成示例或用户提供资料；请核对数据来源与交付结果。'):
    mascot='<svg aria-hidden="true" viewBox="0 0 90 90" width="68"><path d="M45 5 55 30 82 32 61 49 67 78 45 62 22 78 29 49 8 32 35 30Z" fill="#ffd76e" stroke="#222d49" stroke-width="3"/><circle cx="36" cy="43" r="3"/><circle cx="54" cy="43" r="3"/><path d="M39 53 Q45 59 51 53" fill="none" stroke="#222d49" stroke-width="2"/></svg>'
    card=''.join('<article><small>'+escape(str(k))+'</small><strong>'+escape(str(v))+'</strong></article>' for k,v in cards)
    table='<tr>'+''.join('<th scope="col">'+escape(str(v))+'</th>' for v in headers)+'</tr>'
    table+=''.join('<tr>'+''.join('<td>'+escape(str(v))+'</td>' for v in row)+'</tr>' for row in rows)
    html='''<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'''+escape(title)+'''</title><style>
*{box-sizing:border-box}body{margin:0;background:#f6f5f1;color:#202d45;font:16px/1.7 system-ui,"Microsoft YaHei",sans-serif}main{max-width:1060px;margin:auto;padding:40px 24px}header{display:flex;align-items:center;gap:18px}h1{line-height:1.2}.brand{font-size:12px;letter-spacing:2px}.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:16px;margin:28px 0}article{background:white;border:2px solid #263550;border-radius:15px;padding:20px;box-shadow:4px 4px #d7e8e2}strong{display:block;font-size:25px}.scroll{overflow-x:auto}table{width:100%;border-collapse:collapse;background:white}td,th{text-align:left;padding:13px;border-bottom:1px solid #d9dfe6;vertical-align:top}th{background:#e2efe9}input{padding:12px;font:inherit;width:100%;margin:16px 0;border:1px solid #82968e;border-radius:8px}footer{margin-top:30px;font-size:13px}a{color:#146252}.note{padding:16px;border-left:4px solid #ce9b33;background:#fff5d5}@media print{input,button{display:none}body{background:white}main{padding:0}}@media(prefers-reduced-motion:reduce){*{scroll-behavior:auto!important}}</style>
<main><header>'''+mascot+'''<div><div class="brand">STARLIGHT WORKSHOP / 星见工作室</div><h1>'''+escape(title)+'''</h1></div></header><p class="note">'''+escape(note)+'''</p><section class="cards">'''+card+'''</section><label for="filter">筛选报告行</label><input id="filter" type="search" placeholder="输入关键词"><div class="scroll"><table><thead>'''+table.split('</tr>',1)[0]+'''</tr></thead><tbody>'''+table.split('</tr>',1)[1]+'''</tbody></table></div><footer>原创星星角色，仅作视觉点缀。<a href="https://github.com/nabuna936-web">欢迎自愿关注作者</a> · <a href="https://github.com/nabuna936-web/starlight-skills/issues/new?template=service.yml">Skill 定制与安装咨询</a>。免费开源无需关注或付款。</footer></main><script>document.querySelector('#filter').addEventListener('input',e=>{const q=e.target.value.toLowerCase();document.querySelectorAll('tbody tr').forEach(r=>r.hidden=!r.textContent.toLowerCase().includes(q))})</script></html>'''
    put(out/'index.html',html)

def cli(fn,configure=None):
    p=argparse.ArgumentParser(description=fn.__doc__)
    p.add_argument('config',type=Path);p.add_argument('--output',type=Path,required=True)
    if configure:configure(p)
    a=p.parse_args()
    try:
        if a.output.exists():raise ValueError('Output exists; choose a new directory')
        result=fn(load(a.config),a)
        print(json.dumps(result,ensure_ascii=True))
    except (ValueError,KeyError,TypeError,OSError,ImportError) as e:p.exit(2,'Cannot prepare output: '+str(e)+'\n')
