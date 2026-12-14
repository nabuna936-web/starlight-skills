"""Original bounded MCP stdio starter; no shell, file or network tools."""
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
