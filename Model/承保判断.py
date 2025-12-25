import math
import pandas as pd
import random

#df=pd.read_

countries=['Cuba','India']

P={}
P['Cuba']=1.79
#P['India']=

GDP={}
GDP['Cuba']=9500
#GDP['India']=
'''
sum=0;n=0
for i in GDP:
    sum+=GDP[i]
    n+=1
GDP_avg=sum/n
'''
GDP_avg=18000#单位：美元

#经济占比权重系数
a={}
a['Cuba']=0.6
#a['India']=

#该地区极端天气导致预期损失系数
LC={}
LC['Cuba']=0.01
#LC['India']=

#区域投保人初始财富
w={}
w['Cuba']=[10000,20000]
#w['India']=

'''
#赔偿金额
C=[]
'''
'''
#判断是否投保
flag={}
flag{'Cuba'}=[0]*10
flag{'India'}=[0]*10
'''
'''
#1.极端天气发生概率
def p(region,time):
    #求特定region,time内的n和count
    count=0
    return count**n*math.e**(-count)/math.factorial(n)
'''
IC0={}
IC0['Cuba']=712.5
#IC0['India']=
IC={}
#2.保单保费
def ic(country):
    ic=IC0[country]*(1+P[country])*(1+a[country]*GDP[country]/GDP_avg)*(1+LC[country])
    IC[country]=ic
'''
for i in countries:
    ic(i)
'''
ic('Cuba')
print(IC['Cuba'])

C={}
D={}
D['Cuba']=300
r={}
r['Cuba']=0.75
'''
#3.期望赔偿金额
def cc(i):
    global C
    if L[i]>D[i]:
        C[i]=r[i]*(L[i]-D[i])
    else:C[i]=0
'''
'''
for i in countris:
    cc(i)
cc('Cuba')
'''

#4_pre.效用函数
def v(ww):
    return math.log(ww)

#4.投保意愿
def EV(country,j):
    EV_n=P[country]*v(w[country][j]-L)+(1-P[country])*v(w[country][j])
    EV_y=P[country]*v(w[country][j]-IC[country]+C)+(1-P[country])*v(w[country][j]-IC[country])

    if EV_y>EV_n:
        return 1
    return 0

for i in range(len(countries)-1):
    SIS=0
    con=countries[i]
    for j in range(len(w[con])):
        L=w[con][j]/200+50
        if L>D[con]:
            C=r[con]*(L-D[con])
        else:C=0
        print(EV(con,j))
        SIS+=EV(con,j)*IC[con]-C
    print("the SIS of %s is %f"%(con,SIS))
    
