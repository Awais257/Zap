import subprocess, sys
U='/root/.claude/uploads/f30df969-ab4c-5e54-a8aa-f90f210ef1c9/'
CL={'both':U+'f5a7ec41-VID-20261203-WA0158.mp4','gold2':U+'cbf2f77e-VID-20261203-WA0162.mp4','oval2':U+'dc10093a-VID-20261203-WA0157.mp4','pearl2':U+'4b3bc6b7-VID-20261203-WA0156.mp4','box':U+'e3a87efb-VID-20261203-WA0155.mp4','gold':U+'64d02465-VID-20261203-WA0151.mp4',
    'oval':U+'bf85caa0-VID-20261203-WA0153.mp4','pearl':U+'48940c18-VID-20261203-WA0154.mp4'}
START={'both':0.5,'gold2':1.5,'oval2':2.0,'pearl2':1.0,'box':0.2,'gold':1.5,'oval':2.0,'pearl':0.8}
TOPY={'both':200,'gold2':190,'oval2':190,'pearl2':180,'box':250,'gold':230,'oval':1500,'pearl':210}   # where text sits for each clip
SB='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'; SS='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
G='0xF5D27A'
def txt(s,a,b,y,size,col,font=SB):
    s=s.replace("'","’").replace(':','\\:')
    return (f"drawtext=fontfile={font}:text='{s}':x=(w-text_w)/2:y={y}:fontsize={size}:fontcolor={col}:borderw=4:"
            f"bordercolor=black@0.85:shadowx=3:shadowy=3:shadowcolor=black@0.6:"
            f"alpha='if(lt(t,{a}),0,if(lt(t,{a}+0.3),(t-{a})/0.3,if(lt(t,{b}-0.2),1,if(lt(t,{b}),({b}-t)/0.2,0))))'")
def build(order, lines, hookbox, out):
    # order: 4 clip names; lines: 4 (line1,size1,line2,size2); hook gets highlighted band
    durs=[3.3,4.8,4.8,4.3]; offs=[0,3.0,7.5,12.0]; ends=[3.05,7.55,12.05,16.05]
    inp=[]; f=[]
    for i,c in enumerate(order):
        inp+=['-i',CL[c]]; s=START[c]; d=durs[i]
        f.append(f"[{i}:v]trim={s}:{s+d},setpts=PTS-STARTPTS,fps=30,scale=1080:1920,scale=w='trunc(1080*(1+0.06*t/{d})/2)*2':h=-2:eval=frame,crop=1080:1920,eq=saturation=1.18:contrast=1.06:brightness=0.01,setsar=1,format=yuv420p[s{i}]")
    inp+=['-i',CL[END]]
    f.append(f"[4:v]trim={ENDS}:{ENDS+4},setpts=PTS-STARTPTS,fps=30,scale=1080:1920,scale=w='trunc(1080*(1+0.06*t/4)/2)*2':h=-2:eval=frame,crop=1080:1920,eq=saturation=1.18:contrast=1.06:brightness=0.01,setsar=1,format=yuv420p[s4]")
    inp+=['-i',AUDIO]
    tr=['fadewhite','slideleft','fadewhite','circleopen']
    chain="[s0][s1]xfade=transition=fadewhite:duration=0.3:offset=3.0[x1];[x1][s2]xfade=transition=slideleft:duration=0.3:offset=7.5[x2];[x2][s3]xfade=transition=fadewhite:duration=0.3:offset=12.0[x3];[x3][s4]xfade=transition=circleopen:duration=0.3:offset=16.0,vignette=PI/5"
    dt=[f"drawbox=x=0:y=ih-14:w='iw*t/20':h=14:color={G}@0.95:t=fill"]
    for i,(l1,z1,l2,z2) in enumerate(lines):
        y=TOPY[order[i]]; a=offs[i]+(0.15 if i==0 else 0.3); b=ends[i]
        if i==0 and hookbox:  # dark band behind hook for readability
            dt.append(f"drawbox=x=0:y={y-40}:w=iw:h={z1+z2+110}:color=black@0.45:t=fill:enable='lt(t,3.05)'")
        dt.append(txt(l1,a,b,y,z1,'white')); dt.append(txt(l2,a+0.2,b,y+z1+20,z2,G))
    dt+= [txt('COMMENT YOUR FAVOURITE',16.3,20,1420,58,'white'), txt('Perfect for Eid, Weddings & Everyday',16.5,20,1515,46,G),
          f"drawbox=x=110:y=1640:w=860:h=130:color={G}@0.95:t=fill:enable='gte(t,17.0)'",
          f"drawtext=fontfile={SS}:text='ORDER NOW - DM US':x=(w-text_w)/2:y=1640+(130-text_h)/2:fontsize=60:fontcolor=black:enable='gte(t,17.0)'"]
    fc=';'.join(f)+';'+chain+','+','.join(dt)+'[v];[5:a]atrim=0:20,afade=t=out:st=19:d=1[a]'
    cmd=['ffmpeg','-v','error','-y',*inp,'-filter_complex',fc,'-map','[v]','-map','[a]','-t','20','-c:v','libx264','-preset','medium','-crf','21',
         '-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',out]
    subprocess.run(cmd,check=True)
U2="/root/.claude/uploads/f30df969-ab4c-5e54-a8aa-f90f210ef1c9/"
CL.update({'coll':U2+'38ce1508-VID-20261204-WA0044.mp4','oval3':U2+'f8ff1c48-VID-20261203-WA0163.mp4','gold3':U2+'741aaa70-VID-20261203-WA0161.mp4','coll2':U2+'38ce1508-VID-20261204-WA0044.mp4'})
START.update({'coll':0.4,'oval3':0.5,'gold3':1.0,'coll2':6.0})
TOPY.update({'coll':200,'oval3':190,'gold3':190,'coll2':180})
END='oval2'; ENDS=6.0; AUDIO='audio2.wav'
order=['coll','oval3','gold3','coll2']
lines=[('NEW ARRIVAL',100,'Allah Pendant Collection',62),('Sparkling Oval',80,'ALLAH PENDANT',90),
       ('Gold Filigree',80,'ALLAH PENDANT',90),('Which one',84,'WOULD YOU CHOOSE?',76)]
build(order,lines,True,'out/pendants-3-collection-20s.mp4'); print('done')
