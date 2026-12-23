"""G9 reel voice. python3 g9_voice.py lines.json out_prefix   (env: ELEVEN_KEY_FILE, ELEVEN_VOICE)
lines.json = [{"text": "One full sentence.", "tag": "warm, gentle", "pause": 0.5}, ...]
  tag   = delivery direction (never spoken); change it when the feeling changes, not on every line
  pause = silence wanted AFTER this sentence, seconds (default 0.45)
Writes <prefix>.wav (48k mono), <prefix>_words.json [{w,s,e,line}], <prefix>_report.json. Exit 1 = a check failed.
Whole script goes to the expressive model in one take (natural flow), then every pause is measured in the
real waveform and stretched to the length asked for. Word times move with it."""
import sys,json,os,re,base64,subprocess,urllib.request,urllib.error
import numpy as np, soundfile as sf
SR=48000
def tts(text,model,settings):
    key=open(os.environ['ELEVEN_KEY_FILE']).read().strip()
    u=f"https://api.elevenlabs.io/v1/text-to-speech/{os.environ['ELEVEN_VOICE']}/with-timestamps?output_format=mp3_44100_128"
    r=urllib.request.Request(u,json.dumps({'text':text,'model_id':model,'voice_settings':settings}).encode(),{'xi-api-key':key,'Content-Type':'application/json'})
    try: return json.load(urllib.request.urlopen(r,timeout=180))
    except urllib.error.HTTPError as e: sys.exit('TTS_ERROR %s %s'%(e.code,e.read()[:300].decode().replace(key,'***')))
def main(src,pre,speed=0.96,stability=0.5):
    L=json.load(open(src)); text='';spans=[]
    for i,l in enumerate(L):
        if l.get('tag'): text+='['+l['tag']+'] '
        a=len(text); text+=l['text']; spans.append((a,len(text))); text+='\n\n' if l.get('pause',.45)>=.7 else '\n'
    text=text.rstrip(); assert len(text)<2900,'split the script'
    j=tts(text,'eleven_v4',dict(stability=stability,similarity_boost=.8,use_speaker_boost=True,speed=speed))
    open(pre+'_raw.mp3','wb').write(base64.b64decode(j['audio_base64']))
    y=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',pre+'_raw.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],stdout=subprocess.PIPE,check=True).stdout,np.float32).copy()
    al=j['alignment']; S,E=al['character_start_times_seconds'],al['character_end_times_seconds']
    assert ''.join(al['characters'])==text,'alignment text differs'
    hop=240; n=len(y)//hop; db=20*np.log10(np.sqrt((y[:n*hop].reshape(n,hop)**2).mean(1))+1e-7); quiet=db<np.percentile(db,95)-34
    words=[]
    for k,(a,b) in enumerate(spans):
        for m in re.finditer(r'\S+',text[a:b]): words.append(dict(w=m.group(),s=S[a+m.start()],e=E[a+m.end()-1],line=k))
    cuts=[];gaps=[]
    for k in range(len(L)-1):  # real silence around each sentence boundary
        lo=max(0,int((E[spans[k][1]-1]-.45)*SR/hop)); hi=min(n,int((S[spans[k+1][0]]+.35)*SR/hop)); best=(0,(lo+hi)//2);r=0
        for i in range(lo,hi):
            r=r+1 if quiet[i] else 0
            if r>best[0]: best=(r,i-r//2)
        have=best[0]*hop/SR; want=L[k].get('pause',.45); cuts.append((best[1]*hop,max(0,want-have))); gaps.append(round(max(have,want),2))
    out=[];p=0
    for c,add in cuts: out+= [y[p:c],np.zeros(int(add*SR),np.float32)]; p=c
    out.append(y[p:]); z=np.concatenate(out)
    for w in words:
        sh=sum(add for (c,add) in cuts[:w['line']]); w['s']=round(w['s']+sh,3); w['e']=round(w['e']+sh,3)
    first=np.argmax(np.abs(z)>.02)/SR; lead=max(0,first-.05); z=z[int(lead*SR):]
    for w in words: w['s']=max(0,round(w['s']-lead,3)); w['e']=round(w['e']-lead,3)
    sf.write(pre+'.wav',z,SR); json.dump(words,open(pre+'_words.json','w'),indent=0)
    wps=len(words)/(len(z)/SR); rep=dict(seconds=round(len(z)/SR,2),chars_sent=len(text),pauses_after_lines=gaps,words_per_second=round(wps,2),
        ok_pauses=all(g>=.35 for g in gaps),ok_pace=1.6<=wps<=3.1,ok_audio=float(np.abs(z).max())>.1)
    json.dump(rep,open(pre+'_report.json','w')); print(json.dumps(rep)); sys.exit(0 if rep['ok_pauses'] and rep['ok_pace'] and rep['ok_audio'] else 1)
if __name__=='__main__': main(sys.argv[1],sys.argv[2],*(float(x) for x in sys.argv[3:]))
