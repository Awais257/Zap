import subprocess, sys
U='/root/.claude/uploads/f30df969-ab4c-5e54-a8aa-f90f210ef1c9/'
CL={'box':U+'e3a87efb-VID-20261203-WA0155.mp4','gold':U+'64d02465-VID-20261203-WA0151.mp4',
    'oval':U+'bf85caa0-VID-20261203-WA0153.mp4','pearl':U+'48940c18-VID-20261203-WA0154.mp4'}
START={'box':0.2,'gold':1.5,'oval':2.0,'pearl':0.8}
TOPY={'box':250,'gold':230,'oval':1500,'pearl':210}   # where text sits for each clip
SB='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'; SS='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
G='0xF5D27A'
def txt(s,a,b,y,size,col,font=SB):
    s=s.replace("'","’").replace(':','\\:')
    return (f"drawtext=fontfile={font}:text='{s}':x=(w-text_w)/2:y={y}:fontsize={size}:fontcolor={col}:borderw=4:"
            f"bordercolor=black@0.85:shadowx=3:shadowy=3:shadowcolor=black@0.6:"
            f"alpha='if(lt(t,{a}),0,if(lt(t,{a}+0.3),(t-{a})/0.3,if(lt(t,{b}-0.2),1,if(lt(t,{b}),({b}-t)/0.2,0))))'")
PRE={}
SPEED={}
def build(order, lines, hookbox, out):
    # order: 4 clip names; lines: 4 (line1,size1,line2,size2); hook gets highlighted band
    durs=[3.3,4.8,4.8,4.3]; offs=[0,3.0,7.5,12.0]; ends=[3.05,7.55,12.05,16.05]
    inp=[]; f=[]
    for i,c in enumerate(order):
        inp+=['-i',CL[c]]; s=START[c]; d=durs[i]
        sp=SPEED.get(c,1.0); f.append(f"[{i}:v]trim={s}:{s+d/sp:.3f},setpts={sp}*(PTS-STARTPTS),fps=30,{PRE.get(c,'')}scale=1080:1920,scale=w='trunc(1080*(1+0.06*t/{d})/2)*2':h=-2:eval=frame,crop=1080:1920,eq=saturation=1.18:contrast=1.06:brightness=0.01,setsar=1,format=yuv420p[s{i}]")
    inp+=['-i',U+'8e87cf01-VID-20261204-WA0045.mp4']
    f.append(f"[4:v]trim=5.9:9.9,setpts=PTS-STARTPTS,fps=30,scale=1080:1920,scale=w='trunc(1080*(1+0.06*t/4)/2)*2':h=-2:eval=frame,crop=1080:1920,eq=saturation=1.18:contrast=1.06:brightness=0.01,setsar=1,format=yuv420p[s4]")
    inp+=['-i','audio4.wav']
    tr=['fadewhite','slideleft','fadewhite','circleopen']
    chain="[s0][s1]xfade=transition=fadewhite:duration=0.3:offset=3.0[x1];[x1][s2]xfade=transition=slideleft:duration=0.3:offset=7.5[x2];[x2][s3]xfade=transition=fadewhite:duration=0.3:offset=12.0[x3];[x3][s4]xfade=transition=circleopen:duration=0.3:offset=16.0,vignette=PI/5"
    dt=[f"drawbox=x=0:y=ih-14:w='iw*t/20':h=14:color={G}@0.95:t=fill"]
    for i,(l1,z1,l2,z2) in enumerate(lines):
        y=TOPY[order[i]]; a=offs[i]+(0.15 if i==0 else 0.3); b=ends[i]
        if i==0 and hookbox:  # dark band behind hook for readability
            dt.append(f"drawbox=x=0:y={y-40}:w=iw:h={z1+z2+110}:color=black@0.45:t=fill:enable='lt(t,3.05)'")
        dt.append(txt(l1,a,b,y,z1,'white')); dt.append(txt(l2,a+0.2,b,y+z1+20,z2,G))
    dt+= [f"drawbox=x=0:y=170:w=iw:h=210:color=black@0.45:t=fill:enable='gte(t,16.3)'",txt('THE COMPLETE COLLECTION',16.3,20,205,54,'white'), txt('EID  |  WEDDINGS  |  EVERYDAY',16.5,20,290,52,G),
          f"drawbox=x=110:y=1700:w=860:h=130:color={G}@0.95:t=fill:enable='gte(t,17.0)'",
          f"drawtext=fontfile={SS}:text='ORDER NOW - DM US':x=(w-text_w)/2:y=1700+(130-text_h)/2:fontsize=60:fontcolor=black:enable='gte(t,17.0)'"]
    fc=';'.join(f)+';'+chain+','+','.join(dt)+'[v];[5:a]atrim=0:20,afade=t=out:st=19:d=1[a]'
    cmd=['ffmpeg','-v','error','-y',*inp,'-filter_complex',fc,'-map','[v]','-map','[a]','-t','20','-c:v','libx264','-preset','medium','-crf','21',
         '-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',out]
    subprocess.run(cmd,check=True)
mid={'gold':('Handcrafted',80,'ALLAH PENDANTS',92),'oval':('Every stone sparkles',74,'with faith',84),
     'pearl':('Elegant Islamic Designs',66,'Gold Finish & Pearl Drop',58),'box':('Statement Pendant',80,'MADE TO SHINE',84)}
CL.update({'c45':U+'8e87cf01-VID-20261204-WA0045.mp4','gold2':U+'cbf2f77e-VID-20261203-WA0162.mp4','oval2':U+'dc10093a-VID-20261203-WA0157.mp4','pearl2':U+'4b3bc6b7-VID-20261203-WA0156.mp4'})
START.update({'c45':0.3,'gold2':1.5,'oval2':2.0,'pearl2':1.0})
TOPY.update({'c45':110,'gold2':190,'oval2':190,'pearl2':1450})
CL.update({'pblack':U+'21fe487b-VID-20261203-WA0148.mp4','grot':U+'21a1642b-VID-20261203-WA0150.mp4','orot':U+'3b6b15cf-VID-20261203-WA0149.mp4'})
START.update({'pblack':5.0,'grot':1.0,'orot':0.3,'c45':0.0})
TOPY.update({'pblack':90,'grot':190,'orot':190})
PRE['pblack']='crop=iw*0.72:ih*0.72:iw*0.14:ih*0.26,'
SPEED['pblack']=1.16
M={'grot':('Gold Filigree',80,'ALLAH PENDANT',90),'orot':('Sparkling Oval',80,'ALLAH PENDANT',90),
   'c45':('Three Stunning Designs',68,'ONE FOR EVERY OCCASION',60),'pblack':('Elegant Islamic Design',64,'with Pearl Drop',72)}
V={'pendants-5-hookA-360-elegance':(['grot','orot','c45','pblack'],('360\u00b0 OF',100,'PURE ELEGANCE',90)),
   'pendants-5-hookB-turn-heads':(['orot','c45','grot','pblack'],('WEAR IT THIS EID',80,'AND TURN HEADS',86))}
for n,(o,h) in V.items():
    build(o,[h]+[M[c] for c in o[1:]],True,f'out/{n}.mp4'); print('done',n)
