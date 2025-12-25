import math

mapp=[[0]*10 for _ in range(10)]
'''
print("请输入极端天气概率")
p=float(input())
print("请输入利润率")
r=float(input())
'''
p=[[0]*10 for _ in range(10)]
for i in range(10):
    for  j in range(10):
        if i<5 and j<5:
            p[i][j]=0.1
        elif i>=5 and j>=5:
            p[i][j]=0.4
        elif i>=5 and j<5:
            p[i][j]=0.2
        else:
            p[i][j]=0.2

r=[[0]*10 for _ in range(10)]
for i in range(10):
    for j in range(10):
        if (i==4 or i==5) and (j==5 or j== 6 or j==7):
            r[i][j]=4
        else:
             r[i][j]=3.76

z=[(1,4),(2,1),(3,2),(5,7),(6,6),(7,3)]
m=[(1,7),(2,8)]

'''
print("请输入公共措施位置，x、y中间用空格区分,输入'E'结束")
z=[]
k=input()
while k!='E':
    x,y=map(int,k.split())
    z.append((x,y))
    k=input()

print("请输入极端天气坐标，x、y中间用空格区分,输入'E'结束")
m=[]
k=input()
while k!='E':
    x,y=map(int,k.split())
    m.append((x,y))
    k=input()
'''    

def D(point1,point2):
    x1,y1=point1#解包
    x2,y2=point2
    d=math.sqrt((x1-x2)**2+(y1-y2)**2)
    return d
    
def Dinfructure(point):
    s=0
    for i in range(4):
        s+=D(point,z[i])
    return s/4

def Dhazurd(point):
    s=0
    for i in range(len(m)):
        s+=D(point,m[i])
    return s/len(m)

def Y(point):
    x,y=point
    pp=p[x][y]
    rr=r[x][y]
    s=-0.4*Dinfructure(point)+0.3*Dhazurd(point)-0.2*pp+0.1*rr
    return s

maxk=-float('inf')
maxx=-float('inf')
maxy=-float('inf')
for i in range(10):
    for j in range(10):
        k=Y((i,j))
        mapp[i][j]=round(k,2)
        if k>maxk and (i,j) not in z:
            maxk=k
            maxx=i
            maxy=j

output='\n'.join(' '.join(map(str,row))for row in mapp)
print(output)
print("except the stations,schools...")
print("the x of max is %d"%(maxx))
print()
print("the y of max is %d"%(maxy))
