import json
def load():
    ch=[]
    W=json.load(open('align.json'))['words']
    for i,w in enumerate(W):
        s=w['word']
        for k,c in enumerate(s):
            a,b=w['start_s'],w['end_s']
            if '\n' in s and k>s.rfind('\n') and s[:s.rfind('\n')].strip() and i+1<len(W): a=b=W[i+1]['start_s']-.05
            ch.append((c,a,b))
    lines=[];cur=[];word=None
    for c,s,e in ch+[('\n',0,0)]:
        if c in ' \n':
            if word: cur.append(word); word=None
            if c=='\n' and cur: lines.append(cur); cur=[]
        elif word: word[0]+=c; word[2]=e
        else: word=[c,s,e]
    return lines
if __name__=='__main__':
    for i,l in enumerate(load()): print(i,l[0][1],l[-1][2],' '.join(w[0] for w in l))
