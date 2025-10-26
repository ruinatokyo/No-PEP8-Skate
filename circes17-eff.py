from math import cos,sin,pi;from random import randint as R;import pygame as P;P.init();I=P.display.Info();z=100
h=min(I.current_w,I.current_h)-z;r=25;y=1;s=(h-40)/(2*r);t=2*pi/360;C=[R(0,255)for _ in"123"];W=P.display.set_mode((h,h));W.fill(0)
Q=[(int(r*cos(t*j)*s+h/2),int(r*sin(t*j)*s+h/2))for j in range(360)];exec("while 1:\n for i in \
range(360):P.draw.aaline(W,C,Q[i],Q[int(i*y)%360])\n P.display.flip();W.fill(0);C=[max(0,min(255,j+R(-10,10)))for j in C];y+=.05;\
[P.quit()for e in P.event.get()if e.type==P.QUIT]")
