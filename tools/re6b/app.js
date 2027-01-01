const $=id=>document.getElementById(id),key='re6b-phase-beta-v3',colors=['#006b91','#bd4b19','#7045a2','#247c48','#a42e68','#786100','#4258b4','#775044'];let history=[],active=null;const draftWeights={};
const fields=['hypothesis','prediction','control','result','source','binding'];
const attacks=['Memory 0 → Memory 1','Shared root / zeta 0','Missing face and fold','Prime geometry / sprocket ratios','Prime-to-prime recurrence','Paired perspectives / mirror','Templex 1','3E6B / PNP circuitry','Revolving 1'];
attacks.forEach((name,i)=>{const o=document.createElement('option');o.value=String(i+1);o.textContent=`${i+1}. ${name}`;$('attack').append(o)});$('attack').value='9';
function experiment(){return {attack:$('attack').value,...Object.fromEntries(fields.map(f=>[f,$(f).value]))}}
function metadataOK(v){return !v.experiment||(typeof v.experiment==='object'&&v.experiment!==null&&/^[1-9]$/.test(v.experiment.attack)&&fields.every(f=>typeof v.experiment[f]==='string'&&v.experiment[f].length<=4000))}

function valid(v){try{return v&&(v.terms===undefined||(Number.isInteger(v.terms)&&v.terms>=1&&v.terms<=1000))&&metadataOK(v)&&(!v.comparisonWeights||Object.values(v.comparisonWeights).every(x=>Number.isFinite(x)&&x>=0))&&Number.isFinite(v.sigma)&&Number.isFinite(v.t)&&Array.isArray(v.primes)&&Re6b.tracks(v.sigma,v.t,v.primes)}catch{return false}}
try{const a=JSON.parse(localStorage.getItem(key)||localStorage.getItem('re6b-phase-beta-v2')||localStorage.getItem('re6b-phase-beta-v1')||'[]');if(Array.isArray(a))history=a.filter(valid)}catch{}
function save(){try{localStorage.setItem(key,JSON.stringify(history));$('storage').textContent=`${history.length} views saved in this browser. Export for a portable copy.`}catch{$('storage').textContent='Browser storage unavailable or full. History is retained in this tab; export it before closing.'}}
function options(){const old=$('baseline').value;$('baseline').replaceChildren();history.forEach((v,i)=>{const o=document.createElement('option');o.value=i;o.textContent=`View ${i+1} · σ ${v.sigma} · t ${v.t.toFixed(5)}`;$('baseline').append(o)});if(history[old])$('baseline').value=old;$('replay').replaceChildren();history.forEach((v,i)=>{const o=document.createElement('option');o.value=i;o.textContent=`View ${i+1} · attack ${v.experiment?.attack||'unassigned'}`;$('replay').append(o)});$('replay').value=active??history.length-1;}
for(const id of ['sigma','height','primes','terms'])$(id).oninput=()=>{$('pending').textContent='Inputs changed. Record a view to update the plots and comparison.'};
function plot(id,ts,transformed){const size=transformed?Math.max(...ts.map(v=>v.centre+v.radius),1):1.1,scale=150/size,cx=transformed?65:220,cy=180;let s=`<text x="15" y="-15" font-size="16">150 plot units = ${size.toPrecision(5)} units</text><path d="M 15 180 H 425 M ${cx} 25 V 335" stroke="#bcc8c1"/><text x="385" y="170" font-size="14">real</text><text x="${cx+5}" y="20" font-size="14">imag</text>`;ts.forEach((v,i)=>{const c=transformed?v.centre:0,r=transformed?v.radius:v.r,z=transformed?v.L:v.q;s+=`<circle cx="${cx+c*scale}" cy="${cy}" r="${r*scale}" fill="none" stroke="${colors[i]}"/><line x1="${cx+c*scale}" y1="${cy}" x2="${cx+z[0]*scale}" y2="${cy-z[1]*scale}" stroke="${colors[i]}" opacity=".4"/><circle cx="${cx+z[0]*scale}" cy="${cy-z[1]*scale}" r="4" fill="${colors[i]}"/><text x="${15+(i%4)*100}" y="${350+Math.floor(i/4)*26}" fill="${colors[i]}" font-size="15">p=${v.p}</text>`});$(id).innerHTML=s}
function render(){if(!history.length)return;const v=history[active??history.length-1],ts=Re6b.tracks(v.sigma,v.t,v.primes),base=history[Number($('baseline').value)]||history[0],bs=Re6b.tracks(base.sigma,base.t,base.primes);$('rows').replaceChildren();ts.forEach((a,i)=>{const b=bs.find(x=>x.p===a.p),tr=document.createElement('tr');[a.p,a.r.toPrecision(7),Math.hypot(...a.L).toPrecision(7),'WEIGHT_INPUT',a.turns.toFixed(8),a.whole,a.fraction.toFixed(8),b?(a.turns-b.turns).toFixed(8):'Not in saved view',a.L.map(x=>x.toPrecision(7)).join(', ')].forEach(text=>{const td=document.createElement('td');if(text==='WEIGHT_INPUT'){const input=document.createElement('input');input.type='number';input.min='0';input.step='any';input.value=draftWeights[a.p]??v.comparisonWeights?.[a.p]??1;input.setAttribute('aria-label',`Comparison weight for prime ${a.p}`);input.style.width='100px';input.oninput=()=>{draftWeights[a.p]=input.value;$('pending').textContent='Line weights changed. Record a view to save them.'};td.append(input)}else td.textContent=text;tr.append(td)});tr.firstChild.style.color=colors[i];$('rows').append(tr)});plot('qplot',ts,false);plot('lplot',ts,true);$('address').textContent=`s = ${v.sigma} + (${v.t})i · input coordinates (σ, t). Critical line: σ = 0.5. Output circles below use separate coordinates.`;relative(ts);renderSeries(ts,v.terms??20);$('caption').textContent=`Current recorded view: σ=${v.sigma}, t=${v.t}. Increasing t rotates q clockwise. L has its own nonlinear angle.`}
function record(delta=0,revolve=false,replace=false){try{let sigma=Number($('sigma').value),t=Number($('height').value),ps=$('primes').value.split(',').map(x=>Number(x.trim()));if(!$('sigma').value.trim()||!$('height').value.trim())throw Error('Enter both coordinates.');Re6b.tracks(sigma,t,ps);t+=revolve?2*Math.PI/Math.log(ps[0]):delta;const ts=Re6b.tracks(sigma,t,ps);const comparisonWeights={};for(const p of ps){const raw=draftWeights[p]??history[active??history.length-1]?.comparisonWeights?.[p]??1;const w=Number(raw);if(String(raw).trim()===''||!Number.isFinite(w)||w<0)throw Error(`Enter a nonnegative finite weight for prime ${p}.`);comparisonWeights[p]=w}const lineWeights=ts.map(v=>({prime:v.p,sourceMagnitude:v.r,receiverMagnitude:Math.hypot(...v.L),comparisonWeight:comparisonWeights[v.p],semantics:'complex lengths and owner-entered comparison value'}));const terms=Number($('terms').value);const seriesResults=ts.map(a=>Re6b.series(a,terms));if(replace)history=[];history.push({schema:'re6b-analytic-view-v3',terms,seriesResults,experiment:experiment(),recordedAt:new Date().toISOString(),sigma,t,primes:ps,tracks:ts,comparisonWeights,lineWeights});active=history.length-1;$('height').value=t;$('error').textContent='';$('pending').textContent='';save();options();render()}catch(e){$('error').textContent=e.message}}
$('apply').onclick=()=>record();$('advance').onclick=()=>{const raw=$('step').value.trim(),n=Number(raw);if(!raw||!Number.isFinite(n)||n<=0){$('error').textContent='Enter a positive finite height step.';return}record(n)};$('revolve').onclick=()=>record(0,true);$('baseline').onchange=render;
$('export').onclick=()=>{const blob=new Blob([JSON.stringify({schema:'re6b-phase-history-v3',scope:'analytic comparison only; native correspondence unbound',history},null,2)],{type:'application/json'}),url=URL.createObjectURL(blob),a=document.createElement('a');a.href=url;a.download='RE6B_PHASE_HISTORY.json';a.click();setTimeout(()=>URL.revokeObjectURL(url),1000)};
$('clear').onclick=()=>{if(confirm('Clear this beta’s saved views? Export first to retain a portable copy.')){record(0,false,true)}};
function renderSeries(ts,n){$('series').replaceChildren();$('powers').replaceChildren();const fmt=z=>z.map(x=>x.toPrecision(8)).join(', ');const row=(id,values)=>{const tr=document.createElement('tr');values.forEach(x=>{const td=document.createElement('td');td.textContent=x;tr.append(td)});$(id).append(tr)};for(const t of ts){const a=Re6b.series(t,n);row('series',[t.p,n,fmt(a.sum),fmt(a.remainder),a.remainderMagnitude.toPrecision(8),a.residual.toExponential(3)]);for(const b of a.powers.filter(b=>b.k<20||b.k===n-1))row('powers',[t.p,b.k,fmt(b.value),fmt(b.sum),b.turns.toPrecision(10)])}}
function relative(ts){$('relative').replaceChildren();const a=ts[0];for(const b of ts.slice(1)){const tr=document.createElement('tr');for(const x of [`${b.p} / ${a.p}`,(b.turns-a.turns).toPrecision(10),(b.r/a.r).toPrecision(10),(Math.log(a.p)/Math.log(b.p)).toPrecision(10)]){const td=document.createElement('td');td.textContent=x;tr.append(td)}$('relative').append(tr)}}
function restore(i){if(!Number.isInteger(i)||!history[i])throw Error('Select a saved view.');active=i;const v=history[i];$('terms').value=v.terms??20;$('sigma').value=v.sigma;$('height').value=v.t;$('primes').value=v.primes.join(',');for(const p of Object.keys(draftWeights))delete draftWeights[p];$('attack').value=v.experiment?.attack||'9';fields.forEach(f=>$(f).value=v.experiment?.[f]||'');$('pending').textContent='Saved view loaded. Record to append a new experiment.';render()}
function importHistory(payload){if(!payload||!['re6b-phase-history-v1','re6b-phase-history-v2','re6b-phase-history-v3'].includes(payload.schema)||!Array.isArray(payload.history)||!payload.history.length||payload.history.length>10000||!payload.history.every(valid))throw Error('Invalid history: nothing imported.');const incoming=payload.history.map(v=>{const tracks=Re6b.tracks(v.sigma,v.t,v.primes);return {...v,tracks,terms:v.terms??20,seriesResults:tracks.map(t=>Re6b.series(t,v.terms??20)),lineWeights:tracks.map(t=>({prime:t.p,sourceMagnitude:t.r,receiverMagnitude:Math.hypot(...t.L),comparisonWeight:v.comparisonWeights?.[t.p]??1,semantics:'complex lengths and owner-entered comparison value'}))}});history.push(...incoming);active=history.length-1;options();restore(active);save()}
if(history.length){const v=history.at(-1);$('sigma').value=v.sigma;$('height').value=v.t;$('primes').value=v.primes.join(',');options();save();render()}else record();

$('load').onclick=()=>{try{restore(Number($('replay').value));$('error').textContent=''}catch(e){$('error').textContent=e.message}};
$('import').onchange=async()=>{try{const file=$('import').files[0];if(!file)return;if(file.size>10000000)throw Error('Import limit is 10 MB.');importHistory(JSON.parse(await file.text()));$('error').textContent=''}catch(e){$('error').textContent=e.message}finally{$('import').value=''}};
for(const id of ['attack',...fields])$(id).oninput=()=>{$('pending').textContent='Experiment notes changed. Record a view to save them.'};
if(history.length)restore(history.length-1);


// Keep the numerical columns intact and give each wide table its own scroll area.
document.querySelectorAll('.scroll').forEach((panel, index) => {
  const table = panel.querySelector('table');
  const hint = document.createElement('p');
  hint.className = 'table-hint';
  hint.id = 'scroll-hint-' + index;
  hint.textContent = '↔ Scroll horizontally to see all columns.';
  panel.before(hint);
  panel.setAttribute('role', 'region');
  panel.setAttribute('aria-label', panel.closest('details')?.querySelector('summary')?.textContent
    || panel.closest('section').querySelector('h2').textContent);
  function updateHint() {
    const wide = panel.scrollWidth > panel.clientWidth;
    hint.hidden = !wide;
    panel.tabIndex = wide ? 0 : -1;
    if (wide) panel.setAttribute('aria-describedby', hint.id);
    else panel.removeAttribute('aria-describedby');
  }
  updateHint();
  if ('ResizeObserver' in window) {
    const observer = new ResizeObserver(updateHint);
    observer.observe(panel);
    observer.observe(table);
  } else {
    window.addEventListener('resize', updateHint);
    panel.closest('details')?.addEventListener('toggle', updateHint);
  }
});
