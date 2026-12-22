"""A morning prayer | Faith Wright, PALM92 Media. Python 3 + Pillow + FFmpeg."""
import math, wave, array, subprocess, tempfile
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from functools import lru_cache

@lru_cache(None)
def font(size,face='Lato:style=Bold'):
    path=subprocess.check_output(['fc-match','-f','%{file}',face],text=True)
    return ImageFont.truetype(path,size)

def scene(t):
    im=Image.new('RGB',(720,1280),'#101b32')
    d=ImageDraw.Draw(im)
    for y in range(820):
        p=(y/820)**1.7
        d.line((0,y,720,y),tuple(int(v+p*u) for v,u in zip((16,27,50),(224,129,54))))
    sun=692-10*t
    for radius in range(200,99,-1):
        a=round(48*(1-(radius-100)/100)**2)
        ImageDraw.Draw(im,'RGBA').ellipse((360-radius,sun-radius,360+radius,sun+radius),(255,208,123,a//8))
    d.ellipse((260,sun-100,460,sun+100),'#ffe4a1')
    for j,col in enumerate(['#985853','#553d50','#27304a','#101b32']):
        pts=[(x,710+51*j+50*math.sin(x/138+j*2+t*.015*j)+14*math.sin(x/58+j)) for x in range(0,725,4)]
        d.polygon(pts+[(720,1280),(0,1280)],col)
    for k in range(3):
        x=77+24*t+k*54
        y=514+25*math.sin(k*2+t*.4)
        h=6+5*math.sin(t*3+k)
        d.line([(x-16,y-h),(x-6,y-4),(x,y),(x+7,y-5),(x+16,y-h)],'#271e34',3)
    def label(y,txt,size,color='#fff8e9',serif=False):
        face=font(size,'Playfair Display' if serif else 'Lato:style=Bold')
        assert face.getlength(txt)<680
        d.text((360,y),txt,fill=color,font=face,anchor='mm')
    label(116,'P A L M 9 2    /    M E D I A',19,'#ffcf89')
    d.line((308,169,412,169),'#f5c180',2)
    label(268,'A morning prayer',61,serif=True)
    label(363,'PALM92  •  Faith Wright',24)
    lines=[('Lord, before I ask for anything,','let me pause.'),('Thank You for the breath','that woke me this morning.'),('Let someone find courage','in the story I share today.'),('May all the glory be Yours.','Amen.')][int(t/4)]
    label(955,lines[0],38)
    label(1014,lines[1],38)
    d.line((120,1136,600,1136),'#45506a',3)
    d.line((120,1136,120+30*t,1136),'#f2bd76',3)
    label(1192,'F A I T H    /    P R A Y E R',16,'#bdc6d6')
    return Image.blend(Image.new('RGB',im.size,'#101b32'),im,min(1,t*3,(16-t)*3))

def render():
    with tempfile.TemporaryDirectory() as folder:
        sound=str(Path(folder)/'notes.wav')
        rate=44100
        samples=array.array('h',[0])*(rate*16)
        for k,note in enumerate([50,57,64,66,47,54,62,66,43,50,59,62,50,57,66,69]):
            for j in range(min(3,16-k)*rate):
                t=j/rate
                amp=min(1,25*t,(3-t)*3,(16-k-t)*2)*math.exp(-1.45*t)
                samples[k*rate+j]+=int(4700*amp*math.sin(2*math.pi*440*2**((note-69)/12)*t))
        with wave.open(sound,'wb') as w:
            w.setparams((1,2,rate,0,'NONE','NONE'))
            w.writeframes(samples.tobytes())
        p=subprocess.Popen(['ffmpeg','-n','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','720x1280','-r','24','-i','-','-i',sound,'-c:v','libx264','-pix_fmt','yuv420p','-crf','18','-c:a','aac','-movflags','+faststart','Morning-Prayer.mp4'],stdin=subprocess.PIPE)
        for frame in range(384):
            p.stdin.write(scene(frame/24).tobytes())
        p.stdin.close()
        if p.wait(): raise RuntimeError('Export failed')

if __name__=='__main__':
    render()
