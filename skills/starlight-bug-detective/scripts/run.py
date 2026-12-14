"""Turn reproduction, observations and experiments into an auditable diagnosis ledger."""
from support import *

def analyze(c):
    symptom=text(c['symptom']);repro=text(c['reproduction'])
    observations=c['observations'];by_id={}
    for o in observations:
        key=identifier(o['id'])
        if key in by_id:raise ValueError('Duplicate observation ID')
        text(o['description']);by_id[key]=o
    hypotheses=[];ids=set()
    for h in c['hypotheses']:
        key=identifier(h['id'])
        if key in ids:raise ValueError('Duplicate hypothesis ID')
        ids.add(key);text(h['claim']);refs=h.get('evidence_ids',[])
        if any(v not in by_id for v in refs):raise ValueError('Hypothesis references unknown evidence')
        experiment=h.get('experiment',{});result=experiment.get('result','pending')
        if result not in ('pending','supports','refutes','inconclusive'):raise ValueError('Invalid experiment result')
        if result!='pending':text(experiment.get('observed'),'observed');text(experiment.get('action'),'action')
        supported=result=='supports' and bool(refs)
        hypotheses.append({'id':key,'claim':h['claim'],'evidence_ids':refs,'experiment':experiment,'supported_by_user_records':supported})
    root=c.get('root_cause_id');match=next((h for h in hypotheses if h['id']==root),None)
    if root and match is None:raise ValueError('Unknown root cause hypothesis')
    return {'symptom':symptom,'reproduction':repro,'hypotheses':hypotheses,'root_cause_id':root,'root_cause_supported_by_records':bool(match and match['supported_by_user_records']),'experiments_executed_by_script':False,'observations':observations}

def build(c,a):
    result=analyze(c);out=newdir(a.output);dump(out/'diagnosis.json',result)
    lines=['# 故障排查交接','',result['symptom'],'','复现：'+result['reproduction'],'','## 下一步']
    lines += ['- '+h['id']+'：'+h['claim']+'；实验状态 '+h['experiment'].get('result','pending') for h in result['hypotheses']]
    lines+=['','脚本没有执行命令或测试。修复后需按原始复现步骤验证，再检查相关回归。'];put(out/'HANDOFF.md','\n'.join(lines))
    report(out,'故障证据推理台',[('观察',len(result['observations'])),('假设',len(result['hypotheses'])),('根因记录','有支持' if result['root_cause_supported_by_records'] else '待证实')],['假设','主张','证据','实验状态'],[[h['id'],h['claim'],', '.join(h['evidence_ids']),h['experiment'].get('result','pending')] for h in result['hypotheses']],'用户提供的实验记录不等于脚本实际运行过。无支持的假设不标成已确认根因。')
    return result
if __name__=='__main__':cli(build)
