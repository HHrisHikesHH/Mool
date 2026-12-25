#!/usr/bin/env python3
"""Draw the courtyard of story/world/lane.md in flat perspective, as a layout picture to attach when words fail (camera near station E, raised). Needs Pillow.
  python3 tools/make-layout-courtyard.py  ->  style/prompt-pack/layouts/ep03/layout-courtyard.png
The numbers are copied from the plan by hand: if the courtyard changes in lane.md, change them here too."""
import math
from PIL import Image,ImageDraw,ImageFont
S=2;W,H=1536*S,576*S
cam=(11.6,10.2,7.0);th=math.radians(205);pit=math.radians(30);f=(W/2)/math.tan(math.radians(49))
fw=(math.cos(th)*math.cos(pit),math.sin(th)*math.cos(pit),-math.sin(pit)); r=(math.sin(th),-math.cos(th),0)
up=(math.cos(th)*math.sin(pit),math.sin(th)*math.sin(pit),math.cos(pit))
dot=lambda a,b:sum(x*y for x,y in zip(a,b))
def cs(p): d=[a-b for a,b in zip(p,cam)]; return (dot(d,r),dot(d,up),dot(d,fw))
def poly(ps,fill,line=(20,14,8),w=3):
    c=[cs(p) for p in ps];o=[];N=.25
    for i in range(len(c)):
        a,b=c[i],c[(i+1)%len(c)]
        if a[2]>=N:o.append(a)
        if (a[2]>=N)!=(b[2]>=N):
            t=(N-a[2])/(b[2]-a[2]);o.append(tuple(a[k]+t*(b[k]-a[k]) for k in range(3)))
    if len(o)<3:return
    q=[(W/2+f*x/z,H/2-f*y/z) for x,y,z in o]
    d.polygon(q,fill=fill)
    if line:d.line(q+[q[0]],fill=line,width=w*S//2,joint='curve')
im=Image.new('RGB',(W,H),(225,205,165));d=ImageDraw.Draw(im)
h=4.0
poly([(-5,0,0),(11,0,0),(11,12,0),(-5,12,0)],(150,112,68))
# neem crown behind gate wall
import random;random.seed(2)
for i in range(260):
    a=random.random()*6.28;k=random.random()**.5
    x,y,z=cs((5.6+2.8*k*math.cos(a),-.6,h+1.1+1.2*k*math.sin(a)))
    if z>.3:
        X,Y=W/2+f*x/z,H/2-f*y/z;R=26*S;d.ellipse((X-R,Y-R*.6,X+R,Y+R*.6),fill=(28,20,12))
poly([(-5,0,0),(11,0,0),(11,0,h),(-5,0,h)],(176,134,84))
poly([(-5,0,0),(-5,12,0),(-5,12,h),(-5,0,h)],(146,106,64))
poly([(-5,12,0),(11,12,0),(11,12,h),(-5,12,h)],(120,84,50))
g=(84,56,30)
poly([(-1.5,0,0),(1.5,0,0),(1.5,0,3.7),(-1.5,0,3.7)],g); poly([(0,0,0),(0.02,0,0),(.02,0,3.7),(0,0,3.7)],g)
for u in(-1.8,1.5): poly([(u,.05,0),(u+.3,.05,0),(u+.3,.05,h+.2),(u,.05,h+.2)],(160,120,76))
poly([(3.85,.02,0),(4.15,.02,0),(4.15,.02,.32),(3.85,.02,.32)],(255,250,235))
for v in(2.2,3.4,4.6,5.8):
    for a,b in((-1,2.2),(3.8,7)): poly([(a,v,0),(b,v,0),(b,v+.9,0),(a,v+.9,0)],(204,168,112))
def box(u0,u1,v0,v1,t,c):
    s=lambda k:tuple(int(x*k) for x in c)
    poly([(u0,v0,0),(u1,v0,0),(u1,v0,t),(u0,v0,t)],s(.8)); poly([(u1,v0,0),(u1,v1,0),(u1,v1,t),(u1,v0,t)],s(.65)); poly([(u0,v0,t),(u1,v0,t),(u1,v1,t),(u0,v1,t)],c)
box(.9,4.6,10.3,12,.55,(196,154,100))
box(2.5,3.5,8.5,9.4,.55,(168,122,74)); poly([(2.75,8.7,.56),(3.25,8.7,.56),(3.25,9.2,.56),(2.75,9.2,.56)],(50,34,20))
for i in range(3): box(4.75+.26*i,4.93+.26*i,10.4,11.3,.12,(210,170,115))
im=im.resize((1536,576),Image.LANCZOS); im.save(__import__('pathlib').Path(__file__).resolve().parent.parent / 'style/prompt-pack/layouts/ep03/layout-courtyard.png')
