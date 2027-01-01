import torch,sys,time,soundfile as sf,librosa,numpy as np
from qwen_tts import Qwen3TTSModel
from cast import D
torch.set_num_threads(2);k=sys.argv[1]
m=Qwen3TTSModel.from_pretrained('Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign',device_map='cpu',dtype=torch.bfloat16)
for sd in (3,21,42,77):
    t=time.time();torch.manual_seed(sd);tx,ins=D[k];w,sr=m.generate_voice_design(text=tx,language='English',instruct=ins,max_new_tokens=130);y=w[0];h=librosa.yin(y.astype('f4'),fmin=65,fmax=400,sr=sr);r=librosa.feature.rms(y=y)[0];n=min(len(h),len(r));f0=np.median(h[:n][r[:n]>r.max()*.25])
    print(k,sd,round(len(y)/sr,1),'s f0',round(f0),'took',round(time.time()-t),flush=True)
    if f0>175 and len(y)/sr<9.5:sf.write(f'ref_{k}.wav',y,sr);print('CHOSEN',k,sd,flush=True);break
