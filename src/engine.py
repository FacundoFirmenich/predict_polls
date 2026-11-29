"""A double prime: explicit expert assumptions, deterministic scenario envelope.

No synthetic respondents, fitted causal debate effects or calibrated probabilities.
The frozen forecasts are input only. All adjudication uses legal provincial lists.
"""
from pathlib import Path
from itertools import product
from fractions import Fraction
from datetime import datetime,timezone
import json,re,csv,io,zipfile,hashlib,time
import numpy as np

ROOT=Path(__file__).resolve().parent.parent/'data'
raw=(ROOT/'frozen_payload.json').read_bytes()
assert hashlib.sha256(raw).hexdigest()=='9eee28eb86f8413a66120a9dcc4c1cdf39924112033b21c546b7b8527e88e653'
D=json.loads(raw)
P=D['parties'];A=next(m for m in D['models'] if m['id']=='A_PURO');NP=len(P)
T=json.loads((ROOT/'TREND_ARCHIVE.json').read_text(encoding='utf-8'))
CATS=['PP','PSOE','VOX','FA','SALF','PODEMOS','TERR_LEFT','OTHER']
gram=np.array(T['shared_sample_audit']['gram_matrix']);times=np.array(T['shared_sample_audit']['time_centers'])
audit={}
for name,fit in T['trend_models'].items():
 ix=np.array(fit['days'])-2
 sh=np.array([[float(D['tracking'][i+1][k]) for k in CATS] for i in ix]);X=np.column_stack([np.ones(len(ix)),times[ix]-13.5]);precision=np.linalg.inv(gram[np.ix_(ix,ix)])
 abscoef=np.linalg.solve(X.T@precision@X,X.T@precision@sh)
 logcoef=np.linalg.solve(X.T@precision@X,X.T@precision@np.log(sh[:,:-1]/sh[:,-1,None]))
 assert np.max(np.abs(np.r_[logcoef[1],0]-fit['log_ratio_slopes_per_day']))<1e-12
 audit[name]={'absolute_pp_per_day':dict(zip(CATS,map(float,abscoef[1]))),'archived_log_slopes_reproduced':True}
slope=audit['RECENT5']['absolute_pp_per_day'];last=float(times[-1])
central_h=last-13.5;central_loss=-slope['PP']*central_h/100
positive=sum(max(0,slope[k]) for k in ['PSOE','FA']);trend_fa=max(0,slope['FA'])/positive
losses=[0]+[-slope['PP']*(last-anchor)/100 for anchor in [17,13.5,10]]
CER=[.75,.77922,.80];CERA=[.09,.18,.36]
protocol={'created_utc':'2026-11-27T19:22:11.668621+00:00','input_sha256':hashlib.sha256(raw).hexdigest(),
 'primary':'A retained; A_DOUBLE_PRIME is a conditional expert scenario',
 'directions':{'trend_PP':'negative recent-five absolute GLS slope transported only over observed horizon','trend_VOX':'zero, imposed plateau','debate_PP':'negative','debate_VOX':'positive','debate_PSOE':'zero relative to predebate','debate_FA':'positive where a legal FA list is present'},
 'trend':{'source_field_end':'2026-11-21','time_last_effective':last,'anchors':[17,13.5,10],'central_loss_pp':central_loss*100,'loss_grid_pp':[v*100 for v in losses],'FA_fraction_of_predebate_PP_loss':trend_fa,'remaining_predebate_loss_to':'PSOE','null_transport_included':True},
 'debate':{'uncertain_fraction_grid':[.068,.1,.138],'PP_affinity_among_uncertain_grid':[.25,.4,.55],'response_fraction_grid':[0,.25,.5],'FA_fraction_of_redirected_vote_grid':[.5,2/3,.75],
 'central':{'u':.1,'pp_affinity':.4,'response':.25,'FA_fraction':2/3},
 'numerical_weights_status':'Analyst-proposed scenario magnitudes; user supplied signs, not these magnitudes. Not fitted, not a completed formal elicitation, no probabilities assigned.',
 'geographic_rule':'PP-affinity scales with local PP+UPN share relative to CER-weighted national baseline, capped at 1. Donor legal lists keep their local proportions. FA share remains with PP if no legal FA list exists; it is not reassigned to Vox.',
 'scope':'Reallocation of already allocated uncertain resident votes, not additive votes or changed turnout. Same attendance and validity propensity for the uncertain pool. Committed voters unaffected. PSOE unchanged by debate step.'},
 'CER_rates':CER,'CERA_rates':CERA,'CERA_composition':'Unmeasured; held at frozen local A composition as a separate explicit neutral control. No debate uplift imputed abroad.',
 'resident_geography':'Uniform CER turnout within each selected scenario. National percentages recomputed from CER geography; frozen native survey masses not treated as census ballot counts.',
 'uncertainty':'Full min-max envelope of the declared finite scenario grid, no sampling or predictive coverage claim. Not all possible CERA compositions or model errors.',
 'hardware':'local CPU','inference_model_calls':0,'api_cost':0,'randomness':'none; no seed','precision':'float64; independent sequential and rational checks of selected adjudications',
 'custody':'Small compressed new branch; originals, PDFs and frozen versions preserved'}

provs=[]
for pr in D['provinces']:
 ids=np.array([l[0] for l in pr['lists']]);base=np.array([x[0]/100 for x in A['prov'][pr['code']-1]])
 masks={k:np.isin(ids,v) for k,v in {'PP':[0,1],'PSOE':[2],'VOX':[3],'FA':[4]}.items()}
 assert abs(base.sum()-1)<1e-12
 assert all(base[masks[k]].sum()>0 for k in ['PP','PSOE','VOX'])
 provs.append({'pr':pr,'ids':ids,'base':base,'masks':masks,'has_fa':bool(masks['FA'].any()),'pp':float(base[masks['PP']].sum())})
cer_total=sum(x['pr']['cer'] for x in provs);cera_total=sum(x['pr']['cera'] for x in provs)
ppbar=sum(x['pr']['cer']*x['pp'] for x in provs)/cer_total

def alloc(v,x,independent=False,rational=False):
 pr=x['pr'];M=pr['seats'];ids=x['ids'];total=sum(v)
 if rational:
  v=[Fraction(str(float(z))) for z in v];total=sum(v)
  eligible=[i for i,z in enumerate(v) if ids[i]!=51 and z>0 and (M==1 or z*100>=3*total)]
  out=[0]*len(v)
  for _ in range(M):
   best=max(eligible,key=lambda i:(v[i]/(out[i]+1),v[i],-i));out[best]+=1
  return np.array(out,dtype=int)
 eligible=np.flatnonzero((ids!=51)&(v>0)&((M==1)|(v*100>=3*total)))
 if independent:
  out=np.zeros(len(v),dtype=int)
  for _ in range(M):
   best=max(eligible,key=lambda i:(v[i]/(out[i]+1),v[i],-int(i)));out[best]+=1
  return out
 div=np.arange(1,M+1);q=(v[eligible,None]/div).ravel();ii=np.repeat(eligible,M)
 order=np.lexsort((ii,-v[ii],-q));win=ii[order[:M]]
 return np.bincount(win,minlength=len(v))

def shifts(x,loss,u,a,r,w):
 b=x['base'];m=x['masks'];v=b.copy();mp=loss*x['pp']/ppbar
 v[m['PP']]-=mp*b[m['PP']]/x['pp']
 mf=mp*trend_fa if x['has_fa'] else 0
 if mf:v[m['FA']]+=mf*b[m['FA']]/b[m['FA']].sum()
 v[m['PSOE']]+=(mp-mf)*b[m['PSOE']]/b[m['PSOE']].sum()
 pre=v.copy();potential=min(1,a*x['pp']/ppbar);moved=u*r*potential
 mv=moved*(1-w);mf=moved*w if x['has_fa'] else 0
 v[m['PP']]-=(mv+mf)*b[m['PP']]/x['pp']
 v[m['VOX']]+=mv*b[m['VOX']]/b[m['VOX']].sum()
 if mf:v[m['FA']]+=mf*b[m['FA']]/b[m['FA']].sum()
 assert np.max(np.abs(v[m['PSOE']]-pre[m['PSOE']]))==0
 assert v.min()>=0 and abs(v.sum()-1)<1e-12
 assert mv+mf<=u*r+1e-12
 return v,pre

def evaluate(profiles,tr,te,verify=False):
 national=np.zeros(NP);seats=np.zeros(NP,dtype=int);local=[];weights=[];den=0
 for x,post in zip(provs,profiles):
  nr=x['pr']['cer']*tr;ne=x['pr']['cera']*te;weight=nr+ne
  v=(nr*post+ne*x['base'])/weight
  out=alloc(v,x)
  if verify:
   assert np.array_equal(out,alloc(v,x,True))
   assert np.array_equal(out,alloc(v,x,rational=True))
  assert out.sum()==x['pr']['seats']
  np.add.at(seats,x['ids'],out);np.add.at(national,x['ids'],v*weight)
  den+=weight;local.append(out.tolist());weights.append(v)
 assert seats.sum()==350
 national=100*national/den;assert abs(national.sum()-100)<1e-10
 return {'vote_pct':national.tolist(),'seats':seats.tolist(),'right':int(seats[[0,1,3]].sum()),'prov_seats':local,'prov_vote':weights}

