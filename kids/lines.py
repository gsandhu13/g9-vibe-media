import json
def load():
    """Lines of [word, start, end]. A word starts/ends with its own letters: punctuation glued to the next token never moves it.
    The first token holds the tag plus the first letter of verse 1: set L[1][0][1] by hand."""
    ch=[]
    for w in json.load(open('align.json'))['words']:
        for c in w['word']: ch.append((c,w['start_s'],w['end_s']))
    lines=[];cur=[];word=None
    for c,s,e in ch+[('\n',0,0)]:
        if c in ' \n':
            if word:
                if word[1] is not None: cur.append(word)
                word=None
            if c=='\n' and cur: lines.append(cur); cur=[]
            continue
        if word is None: word=['',None,None]
        word[0]+=c
        if c.isalnum(): word[1]=s if word[1] is None else word[1]; word[2]=e
    return lines
if __name__=='__main__':
    for i,l in enumerate(load()): print(i,l[0][1],l[-1][2],' '.join(w[0] for w in l))
