"""Claims 1 (T-2636) and 2 (T-2666) of plan.md, from files.csv. python pace.py"""
import pathlib,numpy as np,pandas as pd
H=pathlib.Path(__file__).resolve().parent;P=pd.read_csv(H.parent/'deep-gulf/positions.csv').set_index('deployment').longitude
D=pd.read_csv(H/'files.csv').rename(columns={'deployment':'dep'});D=D[D.pace.notna()].reset_index(drop=True);D['t']=pd.to_datetime(D.start);D['site']='s'+D.dep.str.split('_s').str[1].str[0]
D['week']=D.t.dt.strftime('%G%V');print('files with a train',len(D),'weeks',D.week.nunique(),'pace middle',D.pace.median().round(3))
r=np.random.default_rng(1);W=D.week.unique();draws=[np.bincount(r.integers(len(W),size=len(W)),minlength=len(W)) for _ in range(20000)];wi={w:i for i,w in enumerate(W)}
q=lambda b:np.nanpercentile(b,[2.5,97.5])
# 1
lon=D.dep.map(lambda d:-89.257 if d.endswith('s7') else P.get(d,-89.0)).astype(float);sol=D.t+pd.to_timedelta(lon/15,'h');h=sol.dt.hour+sol.dt.minute/60;E=D[D.pace<.8].copy();E['half']=np.where((h>=6)&(h<15),'day',np.where(h>=18,'eve',''))[D.pace<.8];E['sd']=sol.dt.date;E['l']=np.log(E.pace);E=E[E.half!=''];U=E.groupby(['site','sd','half']).agg(l=('l','mean'),week=('week','first')).reset_index();U['i']=U.week.map(wi)
def diff(c):
    w=c[U.i.values];n=s=0
    for _,k in U.groupby('site').indices.items():
        a=k[(U.half.values[k]=='day')];b=k[(U.half.values[k]=='eve')];wa,wb=w[a].sum(),w[b].sum()
        if min(wa,wb)>0: m=min(wa,wb);s+=m*((w[a]*U.l.values[a]).sum()/wa-(w[b]*U.l.values[b]).sum()/wb);n+=m
    return 100*(np.exp(s/n)-1)
one=np.ones(len(W));lo,hi=q([diff(c) for c in draws]);v=diff(one);print(f'1. gap by day against evening {v:+.1f}% ({lo:+.1f} to {hi:+.1f}); units {len(U)}',U.groupby(["site","half"]).size().to_dict());print('   VERDICT','agrees' if lo>-4 else 'contradicts' if hi<0 and v<=-2 else 'undecided')
# 2
D=D.sort_values(['dep','t']).reset_index(drop=True);l=np.log(D.pace);D['z']=(l-l.groupby(D.dep).transform('mean'))/l.groupby(D.dep).transform('std');A=[];B=[]
for _,g in D.groupby('dep'):
    if len(g)<10: continue
    t=g.t.values.astype('datetime64[s]').astype(float)/3600;z=g.z.values;w=g.week.map(wi).values
    for i in range(len(g)):
        for j in range(i+1,len(g)):
            d=t[j]-t[i]
            if d>72: break
            if .5<=d<=3.1: A.append((z[i]*z[j],w[i]))
            elif d>=24: B.append((z[i]*z[j],w[i]))
A,B=np.array(A),np.array(B);m=lambda X,c:(X[:,0]*c[X[:,1].astype(int)]).sum()/c[X[:,1].astype(int)].sum();a=[m(A,c) for c in draws];b=[m(B,c) for c in draws];d=np.array(a)-b;qa,qd=q(a),q(d)
print(f'2. likeness A hours apart {m(A,one):+.2f} ({qa[0]:+.2f} to {qa[1]:+.2f}), {len(A)} pairs; B days apart {m(B,one):+.2f}, {len(B)} pairs; A minus B {m(A,one)-m(B,one):+.2f} ({qd[0]:+.3f} to {qd[1]:+.3f})');print('   VERDICT','agrees' if qa[0]>0 and qd[0]>0 else 'contradicts' if qa[1]<.08 else 'undecided')
