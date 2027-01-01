import torch,sys,time,os,soundfile as sf
from qwen_tts import Qwen3TTSModel
from cast import D
torch.set_num_threads(int(os.environ.get('TH','2')));part,seeds=sys.argv[1],[int(x) for x in sys.argv[2].split(',')]
m=Qwen3TTSModel.from_pretrained('Qwen/Qwen3-TTS-12Hz-1.7B-Base',device_map='cpu',dtype=torch.bfloat16)
P={k:m.create_voice_clone_prompt(ref_audio=f'ref_{k}.wav',ref_text=D[k][0],x_vector_only_mode=False) for k in D if os.path.exists(f'ref_{k}.wav')};X=m.create_voice_clone_prompt(ref_audio='ref_J.wav',ref_text=None,x_vector_only_mode=True)
os.makedirs(f'tk{part}',exist_ok=True)
for sd in seeds:
    for l in open(f'../light{part}/lines.txt'):
        i,w,s,*_=l.strip().split('|');f=f'tk{part}/{i}_{sd}.wav'
        if os.path.exists(f):continue
        w='K' if w=='P' else w;torch.manual_seed(sd*101+len(s));t=time.time();a,sr=m.generate_voice_clone(text=s,language='English',voice_clone_prompt=X if i=='prom' else P[w],max_new_tokens=220);sf.write(f,a[0],sr);print(i,sd,round(len(a[0])/sr,2),round(time.time()-t),flush=True)
print('ALLDONE')
