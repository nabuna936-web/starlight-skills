"""Generate a dependency-free MCP stdio starter with a bounded catalog search tool."""
from support import *

SERVER='''"""Original bounded MCP stdio starter; no shell, file or network tools."""
import json,sys
from pathlib import Path
CATALOG=json.loads(Path(__file__).with_name('catalog.json').read_text(encoding='utf-8'))
def handle(request):
    if not isinstance(request,dict) or request.get('jsonrpc')!='2.0':
        return {'jsonrpc':'2.0','id':None,'error':{'code':-32600,'message':'Invalid request'}}
    if 'id' not in request:return None
    rid=request['id'];method=request.get('method')
    def result(v):return {'jsonrpc':'2.0','id':rid,'result':v}
    def error(code,message):return {'jsonrpc':'2.0','id':rid,'error':{'code':code,'message':message}}
    if not isinstance(method,str) or not isinstance(request.get('params',{}),dict):return error(-32600,'Invalid method or params')
    if method=='initialize':
        version=request.get('params',{}).get('protocolVersion','2024-11-05')
        supported=('2024-11-05','2025-03-26','2025-06-18')
        return result({'protocolVersion':version if version in supported else supported[-1],'capabilities':{'tools':{}},'serverInfo':{'name':'starlight-catalog','version':'0.1.0'}})
    if method=='ping':return result({})
    if method=='tools/list':return result({'tools':[{'name':'catalog_search','description':'Search this explicitly provided local catalog; returns at most five records.','inputSchema':{'type':'object','properties':{'query':{'type':'string','minLength':1,'maxLength':200}},'required':['query'],'additionalProperties':False}}]})
    if method=='tools/call':
        params=request.get('params',{});args=params.get('arguments',{});query=args.get('query') if isinstance(args,dict) else None
        if params.get('name')!='catalog_search':return error(-32602,'Unknown tool')
        if not isinstance(query,str) or not query.strip() or len(query)>200 or set(args)!={'query'}:return error(-32602,'Provide only query, 1..200 nonblank characters')
        hits=[v for v in CATALOG if query.casefold() in json.dumps(v,ensure_ascii=False).casefold()][:5]
        return result({'content':[{'type':'text','text':json.dumps({'matches':hits},ensure_ascii=False)}],'isError':False})
    return error(-32601,'Method not found')
def main():
    for line in sys.stdin:
        try:
            request=json.loads(line);reply=handle(request)
        except (ValueError,TypeError,KeyError):reply={'jsonrpc':'2.0','id':None,'error':{'code':-32700,'message':'Invalid JSON or request structure'}}
        if reply is not None:print(json.dumps(reply,ensure_ascii=True),flush=True)
if __name__=='__main__':main()
'''

def build(c,a):
    name=identifier(c['name']);catalog=c['catalog']
    if not isinstance(catalog,list) or len(catalog)>1000 or any(not isinstance(v,dict) for v in catalog):raise ValueError('catalog must contain at most1000 objects')
    out=newdir(a.output);put(out/'server.py',SERVER);dump(out/'catalog.json',catalog)
    dump(out/'client-config.example.json',{'mcpServers':{name:{'command':'python','args':['/absolute/path/to/server.py']}}})
    put(out/'INTEGRATION.md','# MCP 本地目录工具\n\nPython3.11+。将示例配置中的路径替换成自己的绝对路径，在支持 stdio MCP 的客户端中显式配置。不会自动编辑客户端、创建密钥或调用远程服务。这个起点只支持初始化、ping、工具列表和目录搜索，不是完整 MCP SDK。加入外部服务前按官方规范核对版本、分页、错误、认证及写操作授权。\n')
    report(out,'MCP 连接器起点',[('目录记录',len(catalog)),('网络工具',0)],['文件','用途'],[['server.py','stdio JSON-RPC'],['catalog.json','用户提供目录'],['client-config.example.json','手动配置示例']])
    return {'records':len(catalog),'client_modified':False}
if __name__=='__main__':cli(build)
