(async()=>{
 for (const id of ['GGP4-SLG','GGP4-9SX','L1LP-WRB','L1LP-6Y2','L1LP-WTM','L1LP-D5F']) {
  const r=await fetch('https://ancestors.familysearch.org/service/tree/tree-data/published/persons/'+id);
  console.log(id, r.status);
  if(r.ok){const j=await r.json(); console.log(j.person.name, Object.keys(j.person)); console.log(JSON.stringify(j.person).slice(0,1000));}
 }
})();
