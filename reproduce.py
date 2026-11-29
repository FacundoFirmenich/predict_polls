"""Reproduce the frozen 29N provincial scenarios without network or LLM calls."""
from pathlib import Path
import argparse,csv,hashlib,json,sys
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parent/'src'))
import engine as e

ROOT=Path(__file__).resolve().parent
KEY='0.77922_0.18'
def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--output',type=Path,default=ROOT/'reproduced');args=ap.parse_args()
    expected=json.loads((ROOT/'data/expected_results.json').read_text(encoding='utf-8'))
    selected=json.loads((ROOT/'data/selected_archive.json').read_text(encoding='utf-8'))
    results={};province_rows=[];checked=0;boundary_checks=0
    for mid,name in [('A_PURO','PULSO'),('CIS_GAD3','CIS_GAD3'),('CIS_40DB','CIS_40DB')]:
        model=next(m for m in e.D['models'] if m['id']==mid);provs=[]
        for pr in e.D['provinces']:
            ids=np.array([l[0] for l in pr['lists']]);base=np.array([r[0]/100 for r in model['prov'][pr['code']-1]])
            masks={k:np.isin(ids,v) for k,v in {'PP':[0,1],'PSOE':[2],'VOX':[3],'FA':[4]}.items()}
            assert abs(base.sum()-1)<1e-12
            provs.append(dict(pr=pr,ids=ids,base=base,masks=masks,has_fa=bool(masks['FA'].any()),pp=float(base[masks['PP']].sum())))
        e.provs=provs;e.ppbar=sum(x['pr']['cer']*x['pp'] for x in provs)/sum(x['pr']['cer'] for x in provs)
        if mid=='A_PURO':
            atlas=e.evaluate([x['base'] for x in provs],.77922,.18,True)
            assert atlas['seats']==expected['ATLAS']['seats']==selected['comparisons']['ATLAS']['seats']
            assert atlas['right']==177
            record_provinces('ATLAS',atlas,provs,province_rows);atlas.pop('prov_vote');results['ATLAS']=atlas
        profiles=[e.shifts(x,e.central_loss,.1,.4,.25,2/3)[0] for x in provs];central={}
        for tr in [.75,.77922,.8]:
            for te in [.09,.18,.36]:
                key=f'{tr:.5f}_{te:.2f}';r=e.evaluate(profiles,tr,te,key==KEY)
                ref=expected['models'][name]['central'][key]
                assert r['seats']==ref['seats'] and r['prov_seats']==ref['prov_seats']
                assert np.max(np.abs(np.array(r['vote_pct'])-ref['vote_pct']))<1e-11
                if mid=='A_PURO':assert r['seats']==selected['central'][key]['seats'] and r['prov_seats']==selected['central'][key]['prov_seats']
                checked+=len(provs)
                if key==KEY:
                    record_provinces(name,r,provs,province_rows)
                    for front in expected['models'][name]['frontiers']:
                        x=provs[front['code']-1];v=r['prov_vote'][front['code']-1];ids=x['ids']
                        donors=[j for j,i in enumerate(ids) if e.P[int(i)]['short']==front['donor']]
                        receivers=[j for j,i in enumerate(ids) if e.P[int(i)]['short']==front['receiver']]
                        assert len(donors)==len(receivers)==1
                        donor,receiver=donors[0],receivers[0]
                        weight=x['pr']['cer']*.77922+x['pr']['cera']*.18
                        delta=front['transfer_vote_equivalent']/weight;eps=max(1e-10,delta*1e-7)
                        old=int(e.alloc(v,x,True)[np.isin(ids,[0,1,3])].sum())
                        for sign in [-1,1]:
                            changed=v.copy();amount=max(0,min(v[donor],delta+sign*eps));changed[donor]-=amount;changed[receiver]+=amount
                            allocation=e.alloc(changed,x,True);assert np.array_equal(allocation,e.alloc(changed,x,rational=True))
                            new=int(allocation[np.isin(ids,[0,1,3])].sum())
                            assert (new==old) if sign<0 else (new!=old)
                            boundary_checks+=1
                r.pop('prov_vote');central[key]=r
        results[name]=central
    assert [results[n][KEY]['right'] for n in ['PULSO','CIS_GAD3','CIS_40DB']]==[172,174,183]
    args.output.mkdir(parents=True,exist_ok=True)
    (args.output/'results.json').write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    with (args.output/'provincial_results.csv').open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,province_rows[0].keys());w.writeheader();w.writerows(province_rows)
    receipt={'status':'PASS','constituencies':52,'total_seats':350,'provincial_scenario_vectors_checked':checked,'central_independent_and_rational_allocations':4*52,'independent_frontier_side_checks':boundary_checks,'right_seats':{'ATLAS':177,'PULSO':172,'CIS_GAD3':174,'CIS_40DB':183},'LLM_calls':0,'randomness':'none','meaning':'Numerical reproducibility of the frozen scenarios; not an electoral accuracy or interval-coverage validation.'}
    (args.output/'verification.json').write_text(json.dumps(receipt,indent=2)+'\n',encoding='utf-8');print(json.dumps(receipt))
def record_provinces(name,r,provs,rows):
    for x,votes,seats in zip(provs,r['prov_vote'],r['prov_seats']):
        for i,legal in enumerate(x['pr']['lists']):
            party,label=legal[:2]
            rows.append({'model':name,'code':x['pr']['code'],'province':x['pr']['name'],'district_seats':x['pr']['seats'],'legal_list':label,'party_index':party,'group':e.P[party]['short'],'vote_pct':float(votes[i])*100,'seats':seats[i]})
if __name__=='__main__':main()
