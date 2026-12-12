import numpy as np, json
from scipy.stats import norm
from krisps.verdict import *
from llmdrift_data import load
alpha=0.1;tau=0.02;K=8;SEED=20261212
rng=np.random.default_rng(SEED)
D=load(); fams=['gpt-4','gpt-3.5']; tasks=['PRIME_FULL','COUNTAHAPPYNUMBER','HOTPOTQA','USMLE','ARC','OPINIONQA','LEETCODE_EASY','SENSITIVEQ']
methods={'bonferroni':lambda q,l: proc_fixed(q,l,alpha/K),'sidak':lambda q,l: proc_fixed(q,l,1-(1-alpha)**(1/K)),
 'cts':lambda q,l: proc_cts(q,l,alpha),'fvr':lambda q,l: proc_fvr(q,l,alpha),'holm_plain':lambda q,l: proc_holm3(q,l,alpha),
 'per_unit':lambda q,l: proc_fixed(q,l,alpha)}
def wilson_up(x,n,z=1.96):
    p=x/n; return (p+z*z/(2*n)+z*np.sqrt(p*(1-p)/n+z*z/(4*n*n)))/(1+z*z/n)
def stats(Y,S,T):
    # Y,S: (R,K) ; T truth labels (R,K)
    q,lab=qval(Y,S,tau); out={}
    for m,f in methods.items():
        v=f(q,lab); dec=v>0; wr=dec&(v!=T)
        R=dec.sum(-1);V=wr.sum(-1)
        out[m]={'decided':dec.mean(),'fwer_count':int(wr.any(-1).sum()),'n':len(Y),'fvr_per_rep':(V/np.maximum(R,1)),
                'per_task_decided':dec.mean(0),'dec':dec}
    return out
res={}
full={}
for fam in fams:
    for t in tasks:
        o,n=D[(fam,t)]; d=n-o; full[(fam,t)]=(d.mean(),d.std(ddof=1)/np.sqrt(len(d)),len(d))
# ---------- half-split ----------
RH=200; RB=2000
for mode in ['halfsplit','bootstrap']:
    res[mode]={}
    for fam in fams:
        R=RH if mode=='halfsplit' else RB
        Y=np.zeros((R,K));S=np.zeros((R,K));T=np.zeros((R,K),int)
        for j,t in enumerate(tasks):
            o,n=D[(fam,t)]; d=n-o; N=len(d)
            for r in range(R):
                if mode=='halfsplit':
                    p=rng.permutation(N); A=d[p[:N//2]]; B=d[p[N//2:]]
                    Y[r,j]=A.mean(); S[r,j]=A.std(ddof=1)/np.sqrt(len(A)); T[r,j]=truth_label(B.mean(),tau)
                else:
                    A=d[rng.integers(0,N,N)]
                    Y[r,j]=A.mean(); S[r,j]=A.std(ddof=1)/np.sqrt(N); T[r,j]=truth_label(d.mean(),tau)
        res[mode][fam]=stats(Y,S,T)
# ---------- summarise ----------
summary={}
for mode in res:
    summary[mode]={}
    for m in methods:
        dec=np.mean([res[mode][f][m]['decided'] for f in fams])
        x=sum(res[mode][f][m]['fwer_count'] for f in fams); n=sum(res[mode][f][m]['n'] for f in fams)
        fv=np.concatenate([res[mode][f][m]['fvr_per_rep'] for f in fams])
        summary[mode][m]={'decided':dec,'fwer':x/n,'fwer_wilson_up':wilson_up(x,n),'fvr':fv.mean(),'fvr_up':fv.mean()+1.96*fv.std(ddof=1)/np.sqrt(len(fv)),
            'per_task_decided':{f'{f}:{t}':float(res[mode][f][m]['per_task_decided'][j]) for f in fams for j,t in enumerate(tasks)}}
# ---------- H-N1 prediction ----------
pred={}
for mode,scale in [('bootstrap',1.0),('halfsplit',np.sqrt(2))]:
    fw=[]
    for f in fams:
        prod=1
        for t in tasks:
            G,s,N=full[(f,t)]; prod*=1-wrong_prob(G,s*scale,tau,alpha/K)
        fw.append(1-prod)
    pred[mode]={'per_family':fw,'mean':float(np.mean(fw))}
nB=sum(res['bootstrap'][f]['bonferroni']['n'] for f in fams)
obs=summary['bootstrap']['bonferroni']['fwer']; mcse=np.sqrt(max(pred['bootstrap']['mean'],1e-12)*(1-pred['bootstrap']['mean'])/nB)
HN1={'pred':pred,'obs_boot':obs,'mcse':mcse,'pass':abs(obs-pred['bootstrap']['mean'])<=3*mcse,'obs_half':summary['halfsplit']['bonferroni']['fwer']}
# ---------- H-N4 ceiling ----------
ceil={'alpha_over_K':{},'alpha':{}}
for key,a in [('alpha_over_K',alpha/K),('alpha',alpha)]:
    for f in fams:
        for t in tasks:
            G,s,N=full[(f,t)]; ceil[key][f'{f}:{t}']=min(1.0,a+ceiling_decide_prob(G,s,tau,a))
undec_total=0; undec_low=0
for f in fams:
    dec=res['bootstrap'][f]['bonferroni']['dec']
    for j,t in enumerate(tasks):
        u=(~dec[:,j]).sum(); undec_total+=u
        if ceil['alpha'][f'{f}:{t}']<0.5: undec_low+=u
HN4={'ceiling_mean_alpha_over_K':float(np.mean(list(ceil['alpha_over_K'].values()))),'ceiling_mean_alpha':float(np.mean(list(ceil['alpha'].values()))),
     'share_undecided_on_low_ceiling_units':undec_low/max(undec_total,1),'pass':undec_low/max(undec_total,1)>=0.5,'per_unit':ceil}
# ---------- H-N6 Route 3 unseen reference (thirds) ----------
R3=200; a_u=alpha/K
cnt={'unseen':[0,0,0],'seen':[0,0,0]}  # fwer events, decided units, total units
per_task_unseen=np.zeros((2,K)); per_task_seen=np.zeros((2,K)); reps=0
for fi,fam in enumerate(fams):
    fw_u=np.zeros(R3,bool); fw_s=np.zeros(R3,bool)
    for j,t in enumerate(tasks):
        o,n=D[(fam,t)]; N=len(o)
        for r in range(R3):
            p=rng.permutation(N); i1,i2,i3=p[:N//3],p[N//3:2*N//3],p[2*N//3:]
            truth=truth_label((n[i3]-o[i3]).mean(),tau)
            # unseen: J from old on third 1, Yhat from new on third 2
            aJ=a_u/2; a=a_u/2
            po=o[i1].mean(); se_o=o[i1].std(ddof=1)/np.sqrt(len(i1)); zJ=norm.isf(aJ/2)
            rlo,rhi=po-zJ*se_o,po+zJ*se_o
            yh=n[i2].mean(); s=n[i2].std(ddof=1)/np.sqrt(len(i2))
            if s>0:
                c=c_of(np.array(tau/s),a).item(); z=norm.isf(a)
                if yh-rlo< -tau-c*s: v=1
                elif yh-rhi> tau+c*s: v=2
                elif (yh-rlo< tau-z*s) and (yh-rhi> -tau+z*s): v=3
                else: v=0
            else: v=0
            if v>0:
                per_task_unseen[fi,j]+=1; cnt['unseen'][1]+=1
                if v!=truth: fw_u[r]=True
            # seen comparator: paired on thirds 1+2
            i12=np.concatenate([i1,i2]); dd=n[i12]-o[i12]
            vs=verdict(np.array([dd.mean()]),np.array([dd.std(ddof=1)/np.sqrt(len(dd))]),tau,a_u)[0]
            if vs>0:
                per_task_seen[fi,j]+=1; cnt['seen'][1]+=1
                if vs!=truth: fw_s[r]=True
    cnt['unseen'][0]+=fw_u.sum(); cnt['seen'][0]+=fw_s.sum(); reps+=R3
HN6={'unseen_decided':cnt['unseen'][1]/(reps*K),'seen_decided':cnt['seen'][1]/(reps*K),
     'unseen_fwer':cnt['unseen'][0]/reps,'unseen_fwer_up':wilson_up(cnt['unseen'][0],reps),
     'seen_fwer':cnt['seen'][0]/reps,'pass':wilson_up(cnt['unseen'][0],reps)<=0.10,
     'per_task_unseen':{f'{f}:{t}':per_task_unseen[i,j]/R3 for i,f in enumerate(fams) for j,t in enumerate(tasks)},
     'per_task_seen':{f'{f}:{t}':per_task_seen[i,j]/R3 for i,f in enumerate(fams) for j,t in enumerate(tasks)}}
HN2={'a_decided_more_half':summary['halfsplit']['cts']['decided']>summary['halfsplit']['bonferroni']['decided'],
     'a_decided_more_boot':summary['bootstrap']['cts']['decided']>summary['bootstrap']['bonferroni']['decided'],
     'b_boot_fwer_up':summary['bootstrap']['cts']['fwer_wilson_up']}
HN3={'boot_fvr':summary['bootstrap']['fvr']['fvr'],'boot_fvr_up':summary['bootstrap']['fvr']['fvr_up']}
out={'full_data':{f'{f}:{t}':full[(f,t)] for f in fams for t in tasks},'summary':summary,'H_N1':HN1,'H_N2':HN2,'H_N3':HN3,'H_N4':HN4,'H_N6':HN6}
json.dump(out,open('llmdrift_results.json','w'),indent=1,default=float)
for mode in summary:
    print('==',mode)
    for m,v in summary[mode].items(): print(f"  {m:11s} decided {v['decided']:.3f}  fwer {v['fwer']:.4f} (up {v['fwer_wilson_up']:.4f})  fvr {v['fvr']:.4f} (up {v['fvr_up']:.4f})")
print('H-N1',{k:v for k,v in HN1.items()})
print('H-N2',HN2); print('H-N3',HN3)
print('H-N4',{k:v for k,v in HN4.items() if k!='per_unit'}); print(HN4['per_unit'])
print('H-N6',{k:v for k,v in HN6.items() if not k.startswith('per_task')})
