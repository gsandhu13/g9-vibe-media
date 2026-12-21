import json
def load():
    ch=[]
    for w in json.load(open('align.json'))['words']:
        for c in w['word']: ch.append((c,w['start_s'],w['end_s']))
    lines=[];cur=[];word=None
    def endw():
        nonlocal word
        if word: cur.append(word); word=None
    for c,s,e in ch:
        if c=='\n':
            endw()
            if cur: lines.append(cur); cur=[]
        elif c==' ': endw()
        elif word: word[0]+=c; word[2]=e
        else: word=[c,s,e]
    endw()
    if cur: lines.append(cur)
    return lines
if __name__=='__main__':
    for i,l in enumerate(load()): print(i,l[0][1],l[-1][2],' '.join(w[0] for w in l))
