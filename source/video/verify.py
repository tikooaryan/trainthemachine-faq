import sys, subprocess, json
from PIL import Image
f = sys.argv[1]; out = sys.argv[2]
dur = float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
ts = [dur * k for k in (0.17, 0.36, 0.55, 0.74, 0.9, 0.97)]
ims = []
for k, t in enumerate(ts):
    p = f'/tmp/vf_{k}.png'
    subprocess.run(['ffmpeg','-y','-loglevel','error','-ss',str(t),'-i',f,'-frames:v','1','-vf','scale=640:-1',p],check=True); ims.append(Image.open(p))
c = Image.new('RGB', (1290, 365 * 3), 'white')
for k, im in enumerate(ims): c.paste(im, ((k % 2) * 650, (k // 2) * 365))
c.save(out)
v = subprocess.run(['ffmpeg','-i',f,'-af','volumedetect','-vn','-f','null','-'],capture_output=True,text=True).stderr
mv = [l.split(':')[-1].strip() for l in v.splitlines() if 'mean_volume' in l or 'max_volume' in l]
st = subprocess.run(['ffprobe','-v','error','-show_entries','stream=codec_name,width,height','-of','csv=p=0',f],capture_output=True,text=True).stdout.split()
print(round(dur,1), 's', st, 'vol', mv)
