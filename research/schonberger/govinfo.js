(async()=>{
 const queries=['"Madeleine Justus"','"George Justus"','"Marta Justus"','"Magda Krausz"','"Madeleine Krausz"','"Justus" "Krausz"'];
 for(const q of queries){
  const body={query:q,pageSize:30,offsetMark:'*'};
  const r=await fetch('https://api.govinfo.gov/search?api_key=DEMO_KEY',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify(body)});
  const j=await r.json();
  console.log('\n### '+q+' count='+(j.count||j.message));
  for(const x of (j.results||[])){ console.log('  '+x.dateIssued+' | '+x.collectionCode+' | '+x.packageId+' | '+x.granuleId+' | '+(x.title||'').slice(0,90)); }
  await new Promise(r=>setTimeout(r,1300));
 }
})();

