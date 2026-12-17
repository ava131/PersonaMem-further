#!/usr/bin/env python3
import json, sys, os
from tokenizers import Tokenizer
BASE=os.path.dirname(os.path.abspath(__file__))
TOK=Tokenizer.from_file(os.path.join(os.path.dirname(BASE),'tokenizer','tokenizer.json'))
def check(kind,target,n):
    rows=[json.loads(l) for l in open(os.path.join(BASE,kind,'gsm8k.jsonl'),encoding='utf-8')]
    meta=[json.loads(l) for l in open(os.path.join(BASE,kind,'requests.meta.jsonl'),encoding='utf-8')]
    assert len(rows)==n and len(meta)==n, (len(rows),len(meta))
    assert len({m['persona_id'] for m in meta})==n, 'duplicate persona'
    toks=[]
    for r,m in zip(rows,meta):
        s=r['question']
        assert r.get('answer')=='', 'answer not empty'
        t=len(TOK.encode(s).ids)
        assert t==m['qwen_tokens'], (m['persona_id'],t,m['qwen_tokens'])
        assert t<=target, (m['persona_id'],t,target)
        toks.append(t)
    print(kind,'rows',n,'tokens min/med/max',min(toks),sorted(toks)[n//2],max(toks),'OK')
if __name__=='__main__':
    check('32k',32768,520)
    check('64k',65536,259)
