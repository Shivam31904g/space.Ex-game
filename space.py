import pygame
import random
import math
import time
from pygame.locals import *
pygame.mixer.init()
pygame.init()
font=pygame.font.SysFont("David",30)
#hero movement
def hemove(a,b):
    global xh
    global yh
    if xh<=1068 and a:
        xh+=2
        if xh>1068:
            xh=1068
    elif xh>=0 and b:
        xh-=2
        if xh<0:
            xh=0

#herow fire bullet 
def fire():
    global heblength,yh,xhb,bollen
    
    for i in range(0,heblength):
        yhb[i]-=2
    if yhb[heblength-1]%bollen==0:
        heblength+=1
        yhb.append(yh)
        xhb.append(xh)
    if yhb[0]<=-16:
        yhb.pop(0)
        xhb.pop(0)
        heblength-=1

#enimes movement
def enimies():
    global en1len,en2len,en3len,ye1,ye2,ye3,xe1,xe2,xe3,count,en2cou,en3cou,en1cou,count
    i=0
    while i<=en1len-1:
        ye1[i]+=1.75
        if en1cou%random.randint(20,100)==0:
            en1cou=1
            l=en1len
            i=0
            x=random.randint(10,1076)
            y=-24
            f=False
            while(i<5 and l>0):
                yans=y-ye1[l-1]
                xans=x-xe1[l-1]
                val=math.sqrt(yans*yans+xans*xans)
                if val<24:
                    x=random.randint(10,1076)
                elif val>24:
                    f=True
                    break
                l-=1
                i+=1
            g=False
            i=0
            l=en2len
            while(i<5 and l>0 and f):
                yans=y-(ye2[l-1]+4)
                xans=x-(xe2[l-1]+4)
                val=math.sqrt(yans*yans+xans*xans)
                if val<28:
                    x=random.randint(10,1076)
                elif val>28:
                    g=True
                    break
                l-=1
                i+=1
            h=False
            i=0
            l=en2len
            while(i<5 and l>0 and f and g):
                yans=y-(ye2[l-1]+20)
                xans=x-(xe2[l-1]+20)
                val=math.sqrt(yans*yans+xans*xans)
                if val<44:
                    x=random.randint(10,1076)
                elif val>44:
                    h=True
                    break
                l-=1
                i+=1
            if(f and g and h):
                ye1.append(y)
                xe1.append(x)
                en1len+=1
        if ye1[0]>620:
            ye1.pop(0)
            xe1.pop(0)
            en1len-=1
        i+=1
    i=0
    while i<=en2len-1:
        ye2[i]+=1.25
        if en2cou%random.randint(30,100)==0:
            en2cou=1
            l=en2len
            i=0
            x=random.randint(10,1068)
            y=-32
            f=False
            while(i<5 and l>0):
                yans=y-ye2[l-1]
                xans=x-xe2[l-1]
                val=math.sqrt(yans*yans+xans*xans)
                if val<32:
                    x=random.randint(10,1068)
                elif val>32:
                    f=True
                    break
                l-=1
                i+=1
            g=False
            i=0
            l=en1len
            while(i<5 and l>0 and f):
                yans=y+4-ye1[l-1]
                xans=x+4-xe1[l-1]
                val=math.sqrt(yans*yans+xans*xans)
                if val<28:
                    x=random.randint(10,1068)
                elif val>28:
                    g=True
                    break
                l-=1
                i+=1
            h=False
            i=0
            l=en3len
            while(i<5 and l>0 and f and g):
                yans=y-(ye3[l-1]+16)
                xans=x-(xe3[l-1]+16)
                val=math.sqrt(yans*yans+xans*xans)
                if val<48:
                    x=random.randint(10,1068)
                elif val>48:
                    h=True
                    break
                l-=1
                i+=1
            if f and g and h:
                ye2.append(y)
                xe2.append(x)
                en2len+=1
        if ye2[0]>620:
            ye2.pop(0)
            xe2.pop(0)
            en2len-=1
        i+=1
    i=0
    while i<=en3len-1:
        ye3[i]+=1
        if en3cou%random.randint(30,100)==0:
            en3cou=1
            l=en3len
            i=0
            x=random.randint(10,1036)
            y=-64
            f=False
            while(i<5 and l>1):
                yans=y+20-ye1[l-1]
                xans=x+20-xe1[l-1]
                val=math.sqrt(yans*yans+xans*xans)
                if val<44:
                    x=random.randint(10,1036)
                elif val>44:
                    f=True
                    break
                l-=1
                i+=1
            g=False
            i=0
            l=en1len
            while(i<5 and l>0 and f):
                yans=y+20-ye1[l-1]
                xans=x+20-xe1[l-1]
                val=math.sqrt(yans*yans+xans*xans)
                if val<44:
                    x=random.randint(10,1036)
                elif val>44:
                    g=True
                    break
                l-=1
                i+=1
            h=False
            i=0
            l=en2len
            while(i<5 and l>0 and f and g):
                yans=y+16-ye2[l-1]
                xans=x+16-xe2[l-1]
                val=math.sqrt(yans*yans+xans*xans)
                if val<48:
                    x=random.randint(10,1036)
                elif val>48:
                    h=True
                    break
                l-=1
                i+=1
            if f and g and h:      
                ye3.append(y)
                xe3.append(x)
                en3len+=1
        if ye3[0]>620:
            ye3.pop(0)
            xe3.pop(0)
            en3len-=1
        i+=1
    en3cou+=1
    en2cou+=1
    en1cou+=1

#colision logic
def coli1():
    global ye1,xe1,yhb,score,xhb,en1len,heblength,en2len,en3len,xe2,xe3,ye2,ye3,yh,xh,heartcount,heartchange,ebullen
    if ebullen>0:
        xheb=xh+4-xeb[0]
        yheb=yh+4-yeb[0]
        dst=math.sqrt(xheb*xheb+yheb*yheb)
        if dst<28:
            xeb.pop()
            yeb.pop()
            heartcount-=1
            ebullen-=1
            if heartcount==0:
                lose()
    i=0
    while i<heblength:
        j=0
        while j<en1len:
            sty=yhb[i]+4-ye1[j]
            stx=xhb[i]+4-xe1[j]
            hsty=yh+4-ye1[j]
            hstx=xh+4-xe1[j]
            var=math.sqrt(sty*sty+stx*stx)
            if var<21:
                score+=1
                pygame.mixer.Sound.play(colso)
                yhb.pop(i)
                xhb.pop(i)
                ye1.pop(j)
                xe1.pop(j)
                en1len-=1
                heblength-=1
                i-=1
                j-=1
            hvar=math.sqrt(hsty*hsty+hstx*hstx)
            if hvar<28:
                ye1.pop(j)
                xe1.pop(j)
                en1len-=1
                heartcount-=1
                if heartcount==0:
                        lose()
                j-=1
            j+=1
        j=0
        while j<en2len:
            sty=yhb[i]-ye2[j]
            stx=xhb[i]-xe2[j]
            hsty=yh-ye2[j]
            hstx=xh-xe2[j]
            var=math.sqrt(sty*sty+stx*stx)
            if var<32:
                score+=1
                pygame.mixer.Sound.play(colso)
                yhb.pop(i)
                xhb.pop(i)
                ye2.pop(j)
                xe2.pop(j)
                en2len-=1
                heblength-=1
                i-=1
                j-=1
            hvar=math.sqrt(hsty*hsty+hstx*hstx)
            if hvar<32:
                ye2.pop(j)
                xe2.pop(j)
                en2len-=1
                if heartchange:
                    heartchange=False
                    heartcount-=1
                    if heartcount==0:
                        lose()

                else:
                    heartchange=True
                j-=1
            j+=1
        j=0
        while j<en3len:
            sty=yhb[i]-(ye3[j]+16)
            stx=xhb[i]-(xe3[j]+16)
            hsty=yh-(ye3[j]+16)
            hstx=xh-(xe3[j]+16)
            var=math.sqrt(sty*sty+stx*stx)
            if var<48:
                score+=1
                pygame.mixer.Sound.play(colso)
                yhb.pop(i)
                xhb.pop(i)
                ye3.pop(j)
                xe3.pop(j)
                en3len-=1
                heblength-=1
                i-=1
                j-=1
            hvar=math.sqrt(hsty*hsty+hstx*hstx)
            if hvar<48:
                ye3.pop(j)
                xe3.pop(j)
                en3len-=1
                heartcount-=1
                if heartcount==0:
                        lose()
                j-=1
            j+=1
        i+=1

#import images and sound
surface=pygame.display.set_mode((1100,620))
hero=pygame.image.load(r"C:\Users\Shivam123452\AppData\Local\Programs\Python\Space.EX\all pngs\spaceship (1).png")
enemi1=pygame.image.load(r"C:\Users\Shivam123452\AppData\Local\Programs\Python\Space.EX\all pngs\ufo.png")
enemi2=pygame.image.load(r"C:\Users\Shivam123452\AppData\Local\Programs\Python\Space.EX\all pngs\enime2.png")
enemi3=pygame.image.load(r"C:\Users\Shivam123452\AppData\Local\Programs\Python\Space.EX\all pngs\space-ship.png")
herobul=pygame.image.load(r"C:\Users\Shivam123452\AppData\Local\Programs\Python\Space.EX\all pngs\rec.png")
enemibul=pygame.image.load(r"C:\Users\Shivam123452\AppData\Local\Programs\Python\Space.EX\all pngs\record.png")
heart=pygame.image.load(r"C:\Users\Shivam123452\AppData\Local\Programs\Python\Space.EX\all pngs\heart.png")
replay=pygame.image.load(r"C:\Users\Shivam123452\AppData\Local\Programs\Python\Space.EX\all pngs\repeat.png")
space=pygame.image.load(r"C:\Users\Shivam123452\AppData\Local\Programs\Python\Space.EX\all pngs\pexels-philippedonn-1169754.jpg")
play=pygame.image.load(r"C:\Users\Shivam123452\AppData\Local\Programs\Python\Space.EX\all pngs\play-button.png")
crash=pygame.mixer.Sound(r"C:\Users\Shivam123452\AppData\Local\Programs\Python\Space.EX\all pngs\foxolotl1-laser-439576.mp3")
click=pygame.mixer.Sound(r"C:\Users\Shivam123452\AppData\Local\Programs\Python\Space.EX\all pngs\u_2fbuaev0zn-select-sound-121244.mp3")
sound=pygame.mixer.music.load(r"C:\Users\Shivam123452\AppData\Local\Programs\Python\Space.EX\all pngs\original_soundtrack-game-gaming-video-game-music-471936 (1).mp3")
colso=pygame.mixer.Sound(r"C:\Users\Shivam123452\AppData\Local\Programs\Python\Space.EX\all pngs\freesound_crunchpixstudio-button-394464.mp3")
pygame.display.set_caption("SPACE.EX")
pygame.display.set_icon(hero)
xh=608
yh=588
bollen=28
score=0
highscor=0

xhb=[xh]
yhb=[yh]
heblength=1
xe1=[random.randint(10,1074)]
ye1=[-24]
en1len=1

xe2=[]
ye2=[]
en2len=0

xe3=[]
ye3=[]
en3len=0

en2cou=1
en3cou=1
en1cou=1

xha=[1076,1052,1028,1004,980]
heartcount=5
heartchange=False

xeb=[]
yeb=[]
ebullen=0
ebulco=0

a,b,=False,False


#lose window
def lose():
    pygame.mixer.music.pause()
    pygame.mixer.Sound.play(crash)
    global heartcount,xh,yh,bollen,heblength,score,highscor,en1len,en2len,en3len,en2cou,en3cou,en1cou,heartchange,ebullen
    run=True
    while run:
        for i in pygame.event.get():
            if i.type==QUIT:
                pygame.quit()
            if i.type==pygame.MOUSEBUTTONDOWN:
                x,y=pygame.mouse.get_pos()
                if((x>534 and x<566) and(y>294 and y<326)):
                    score=0
                    pygame.mixer.Sound.play(click)
                    xh=608
                    yh=588
                    bollen=28
                    xhb.clear()
                    yhb.clear()
                    xe1.clear()
                    ye1.clear()
                    xe2.clear()
                    ye2.clear()
                    xe3.clear()
                    ye3.clear()
                    if(ebullen>0):
                        xeb.pop()
                        yeb.pop()
                        ebullen-=1

                    xhb.append(xh)
                    yhb.append(yh)
                    heblength=1
                    xe1.append(random.randint(10,107))
                    ye1.append(-24)
                    en1len=1

                    
                    en2len=0

                    
                    en3len=0

                    en2cou=1
                    en3cou=1
                    en1cou=1

                    xha=[1076,1052,1028,1004,980]
                    heartcount=5
                    heartchange=False
                    pygame.mixer.music.play(-1,0)
                    run=False
                    break
        highscor=max(score,highscor)
        surface.blit(space,(-10,-10))
        line1=font.render("Game Over!",True,(205,255,255))  
        surface.blit(line1,(470,170))
        line2=font.render(f"Score={score}",True,(205,255,255))  
        surface.blit(line2,(470,210))
        line3=font.render(f"High Score={highscor}",True,(205,255,255))  
        surface.blit(line3,(470,250))

        surface.blit(replay,(534,294))
        pygame.display.update()


#starting view
go=True
while go:
    for i in pygame.event.get():
        if i.type==QUIT:
            pygame.quit()
        if i.type==pygame.MOUSEBUTTONDOWN:
                x,y=pygame.mouse.get_pos()
                if((x>534 and x<566) and(y>294 and y<326)):
                    go=False
                    pygame.mixer.Sound.play(click)
                    break
        surface.blit(space,(-10,-10))
        surface.blit(play,(534,294))
        pygame.display.update()


#game musice start
pygame.mixer.music.play(-1,0)


#game loop
while True:
    for i in pygame.event.get():
        pygame.key.set_repeat(20)
        if i.type==QUIT:
            pygame.quit()
        if i.type==KEYDOWN:
            if i.key==K_ESCAPE:
                pygame.quit()
            if i.key==K_RIGHT or i.key==K_d:
                a=True
                hemove(a,b)
                a=False
            if i.key==K_LEFT or i.key==K_a:
                b=True
                hemove(a,b)
                b=False
    # enemi()
    fire()
    coli1()
    enimies()
    coli1()
    
    # surface.fill((0,0,0))
    surface.blit(space,(-10,-10))
    if ebullen==0:
        xeb=[random.randint(10,1060)]
        yeb=[-25]
        ebullen+=1
    if en1len!=0:
        surface.blit(enemibul,(xeb[0],yeb[0]))
        yeb[0]+=3
        if yeb[0]>622:
            ebullen=0
            xeb.pop()
            yeb.pop()
    
    
    if en1len==0:
        xe1=[random.randint(10,1076)]
        ye1=[-24]
        en1len=1 
    for i in range(0,en1len):
        surface.blit(enemi1,(xe1[i],ye1[i]))
    if en2len==0:
            xe2=[random.randint(10,1068)]
            ye2=[-32]
            en2len=1
    for j in range(0,en2len):
        surface.blit(enemi2,(xe2[j],ye2[j]))
    if en3len==0:
            xe3=[random.randint(10,1036)]
            ye3=[-64]
            en3len=1 
    for k in range(0,en3len):
        surface.blit(enemi3,(xe3[k],ye3[k]))
    for i in range(0,heblength):
        surface.blit(herobul,(xhb[i]+4,yhb[i]-16))
    for t in range(0,heartcount):
        surface.blit(heart,(xha[t],0))
    surface.blit(hero,(xh,yh))
    line2=font.render(f"Score:{score}",True,(205,255,255))  
    surface.blit(line2,(10,0))


    pygame.display.update()
    time.sleep(0.01)

