import json,glob,os
from faster_whisper import WhisperModel
m=WhisperModel(os.path.expanduser('~/.club-videos/modelos/faster-whisper-large-v3-turbo'),device='cpu',compute_type='int8',cpu_threads=4)
s,_=m.transcribe('voz.mp3',language='es',word_timestamps=True,beam_size=1)
W=[(w.word.strip(),round(w.start,2),round(w.end,2),round(w.probability,2)) for x in s for w in x.words]
json.dump(W,open('oido.json','w'),ensure_ascii=False)
print(len(W));print(' '.join(f"{w[0]}@{w[1]}" for w in W)); print('dudosas',[w for w in W if w[3]<.6])
print('pausas',[(W[i][0],round(W[i+1][1]-W[i][2],2)) for i in range(len(W)-1) if W[i+1][1]-W[i][2]>.7])
