"""Review prose and compare a supplied revision while protecting numeric facts and quotes."""
import re
from collections import Counter
from support import *

def protected(value):
    return {'numbers':Counter(re.findall(r'(?<!\w)[+-]?\d+(?:[.,]\d+)*(?:%|元|美元|天)?',value)),
            'quotes':Counter(re.findall(r'“[^”]*”|「[^」]*」|"[^"\n]*"',value)),
            'links':Counter(re.findall(r'https?://[^\s<>]+',value))}

def analyze(c):
    original=text(c['text']);revision=c.get('revision');flags=[]
    fillers=['值得注意的是','赋能','综上所述','毫无疑问','在当今','delve into','game-changing','leverage']
    for word in fillers:
        for m in re.finditer(re.escape(word),original,re.I):flags.append({'kind':'optional_style_review','offset':m.start(),'text':m.group(),'reason':'检查是否能换成具体动作或事实；不自动删除'})
    for m in re.finditer(r'[^。！？.!?\n]{100,}',original):flags.append({'kind':'long_sentence','offset':m.start(),'text':m.group()[:120],'reason':'可考虑按因果或动作拆句，不改变结论'})
    changes=[]
    if revision is not None:
        revision=text(revision,'revision');before,after=protected(original),protected(revision)
        for kind in before:
            if before[kind]!=after[kind]:changes.append({'kind':kind,'removed':dict(before[kind]-after[kind]),'added':dict(after[kind]-before[kind])})
    return {'style_flags':flags,'protected_changes':changes,'revision_provided':revision is not None,'ready_for_human_review':revision is not None and not changes,'fact_check_performed':False}

def build(c,a):
    result=analyze(c);out=newdir(a.output);dump(out/'review.json',result)
    if c.get('revision') is not None:put(out/'revision.txt',c['revision'])
    put(out/'EDIT-NOTES.md','# 文字编辑核对\n\n先确认读者、目的、作者语气。风格提示不是错误判决，也不是 AI 生成检测分数。\n\n数字、引文和链接比对只检查表面一致性；人名、承诺、因果和专业事实仍需逐项人工核对。\n')
    report(out,'文字润色事实护栏',[('风格提示',len(result['style_flags'])),('保护字段变化',len(result['protected_changes'])),('改稿','已提供' if result['revision_provided'] else '待提供')],['类型','位置','提示'],[[f['kind'],f['offset'],f['reason']] for f in result['style_flags']],'不承诺绕过 AI 检测。保留作者事实、引文、观点强度与明确约定，不用润色掩盖信息变化。')
    return result
if __name__=='__main__':cli(build)
