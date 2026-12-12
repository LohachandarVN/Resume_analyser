const $ = id => document.getElementById(id);
async function refresh(){
  const response = await fetch('/api/history');
  if(!response.ok) throw Error('History unavailable');
  const rows = await response.json();
  $('history').replaceChildren();
  for(const row of rows){const p=document.createElement('p');p.textContent=`${row.score}% | Matched: ${row.matched || 'None'} | Missing: ${row.missing || 'None'} | ${row.created_at} UTC`;$('history').append(p);}
  if(!rows.length) $('history').textContent='No analyses yet.';
}
$('demo').onclick=()=>{$('resume').value='Java, HTML, CSS, Git and OOP.';$('job').value='Required: Java, SQL, HTML, CSS, JavaScript.';};
$('form').onsubmit=async event=>{event.preventDefault();$('error').textContent='';try{const response=await fetch('/api/analyze',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({resume:$('resume').value,job:$('job').value})});const data=await response.json();if(!response.ok) throw Error(data.error);$('result').hidden=false;$('score').textContent=data.score===null?'No recognized required skills':`${data.score}%`;$('bar').value=data.score??0;$('matched').textContent=data.matched.join(', ')||'None';$('missing').textContent=data.missing.join(', ')||'None';await refresh();}catch(e){$('error').textContent=e.message;}};
refresh().catch(e=>$('error').textContent=e.message);
