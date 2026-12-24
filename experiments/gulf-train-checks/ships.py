"""Claim 3 (T-2706) of plan.md, from files.csv, passes.csv and days.csv. python ships.py. Times in passes.csv are seconds since 1970, UTC."""
import pathlib,sys,numpy as np,pandas as pd
H=pathlib.Path(__file__).resolve().parent;V=pd.read_csv(H/'passes.csv').rename(columns={'deployment':'dep','closest':'t','km':'r','first_in_6':'a','last_in_6':'b'});have=set(pd.read_csv(H/'days.csv',dtype=str).day)
D=pd.read_csv(H/'files.csv').rename(columns={'deployment':'dep'});D=D[D.dep!='dep01_s9_1'].copy()  # no position known
D['share']=D.with_train/D.half_minutes;D['t']=pd.to_datetime(D.start).astype('datetime64[ns]').astype('int64')/1e9+150;stamp=lambda s:pd.to_datetime(s,unit='s').strftime('%Y%m%d')
D=D[[all(stamp(t+x) in have for x in(-7200,0,7200)) for t in D.t]].reset_index(drop=True)
if __name__=='__main__':
    n=len(D);near=np.zeros(n,bool);hit={2:np.zeros(n,bool),6:np.zeros(n,bool)}
    for i,(dep,t) in enumerate(zip(D.dep,D.t)):
        k=V[V.dep==dep];near[i]=((k.a<t+7200)&(k.b>t-7200)).any();w=k[(t-k.t>=2700)&(t-k.t<=6300)]
        for c in hit: hit[c][i]=(w.r<c).any()
    D['near']=near;hod=(D.t/3600)%24;week=np.array([pd.to_datetime(t,unit='s').strftime('%G%V') for t in D.t])
    for c in(2,6):
        for lab,use in(('without dep03_s1',D.dep!='dep03_s1'),('all recorders',D.dep==D.dep)):
            L=[]
            for i in np.flatnonzero(hit[c]&use.values):
                dd=np.abs(hod-hod[i]);j=np.flatnonzero((D.dep==D.dep[i]).values&~near&(np.minimum(dd,24-dd)<=3)&(abs(D.t-D.t[i])>=2*86400)&(abs(D.t-D.t[i])<=30*86400))
                if len(j): L.append((i,j))
            print(f'ship under {c} km, {lab}: files {n}, quiet {int((~near).sum())}, after a ship {int((hit[c]&use).sum())}, with a match {len(L)}',end='')
            if len(L)>=30:
                s=D.share.values;o=np.array([s[i] for i,_ in L]);e=np.array([s[j].mean() for _,j in L]);W,k=np.unique(week[[i for i,_ in L]],return_inverse=True);r=np.random.default_rng(1);b=[]
                for _ in range(2000): m=np.bincount(r.integers(len(W),size=len(W)),minlength=len(W))[k];b.append(1-(m*o).sum()/max((m*e).sum(),1e-9))
                lo,hi=np.percentile(b,[2.5,97.5]);v=1-o.sum()/e.sum();print(f' | share {o.mean():.3f} v {e.mean():.3f}, loss {100*v:+.0f}% ({100*lo:+.0f} to {100*hi:+.0f}) ->','agrees' if hi<.2 else 'contradicts' if lo>0 else 'undecided',end='')
            print()
