import os,collections
d=os.environ.get("MAKEFUN_INPUT_DIR","/input");o=os.environ.get("MAKEFUN_OUTPUT_DIR","/output")
f=os.listdir(d)[0]
L=open(d+"/"+f).read().split("\n")
i=0;t=int(L[i]);i+=1;A=[]
for _ in range(t):
    r,c=map(int,L[i].split());i+=1
    g=L[i:i+r];i+=r
    sx=sy=ex=ey=0
    for y in range(r):
        x=g[y].find("S")
        if x>=0:sx,sy=x,y
        x=g[y].find("E")
        if x>=0:ex,ey=x,y
    D=[[-1]*c for _ in range(r)];D[sy][sx]=0;q=collections.deque([(sx,sy)]);a=-1
    while q:
        x,y=q.popleft()
        if x==ex and y==ey:a=D[y][x];break
        for dx,dy in((1,0),(-1,0),(0,1),(0,-1)):
            nx,ny=x+dx,y+dy
            if 0<=nx<c and 0<=ny<r and g[ny][nx]!="#" and D[ny][nx]<0:
                D[ny][nx]=D[y][x]+1;q.append((nx,ny))
    A.append(str(a))
open(o+"/"+f[:-3]+".out","w").write("\n".join(A)+"\n")
