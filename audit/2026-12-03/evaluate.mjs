import {readFile} from 'node:fs/promises';
function evaluate(forecasts,outcome) {
  const close=(a,b,t=1e-8)=>Math.abs(a-b)<t;
  const sum=a=>a.reduce((x,y)=>x+y,0);
  if(sum(outcome.parties.map(x=>x.seats))!==350)throw Error('Observed seats must sum350');
  if(sum(outcome.parties.map(x=>x.votes))+outcome.blank_votes!==outcome.valid_votes)throw Error('Valid-vote denominator mismatch');
  if(outcome.valid_votes+outcome.invalid_votes!==outcome.voters)throw Error('Participation numerator mismatch');
  const rows=[];
  for(const [name,index] of Object.entries(outcome.matching_indices)){
    const o=outcome.parties.find(x=>x.name===name);
    if(!o)throw Error('Unmatched source '+name);
    for(const [model,f] of Object.entries(forecasts.models)){
      if(sum(f.seats)!==350||!close(sum(f.vote_pct),100))throw Error('Forecast totals mismatch '+model);
      const actual=100*o.votes/outcome.valid_votes;
      rows.push({party:forecasts.parties[index],model,forecast_pct:f.vote_pct[index],observed_pct:actual,error_pp:f.vote_pct[index]-actual,forecast_seats:f.seats[index],observed_seats:o.seats,error_seats:f.seats[index]-o.seats});
    }
  }
  const rightObserved=sum(outcome.parties.filter(x=>['PP','UPN-PP','VOX'].includes(x.name)).map(x=>x.seats));
  const blocks=Object.fromEntries(Object.entries(forecasts.models).map(([k,f])=>{
    const point=f.seats[0]+f.seats[1]+f.seats[3];
    if(point!==f.right)throw Error('Published block mismatch '+k);
    return [k,{predicted:point,observed:rightObserved,error:point-rightObserved,band:[point-3,point+3],observed_inside_presentation_band:rightObserved>=point-3&&rightObserved<=point+3}];
  }));
  return {status:'PASS_ARITHMETIC_PROVISIONAL_COMPARISON',comparability:'Forecast includes assumed CERA18%; observed excludes final CERA. Differences are provisional, not final adjudicated forecast errors.',turnout_cer_pct:100*outcome.voters/outcome.reporting_census,rows,blocks,forecast_rows:forecasts.parties.length,observed_rows:outcome.parties.length};
}
const read=async n=>JSON.parse(await readFile(new URL(n,import.meta.url),'utf8'));
console.log(JSON.stringify(evaluate(await read('published_forecasts.json'),await read('outcome_provisional.json')),null,2));
