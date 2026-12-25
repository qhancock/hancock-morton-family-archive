const fs=require('fs');
(async()=>{
 const r=await fetch('https://ancestors.familysearch.org/service/tree/tree-data/published/persons/L1LP-74H');
 console.log(r.status, r.headers.get('content-type'));
 const j=await r.json(); fs.writeFileSync('lajos.json',JSON.stringify(j,null,2));
 console.log(Object.keys(j));
 const d=j.data||j; console.log(Object.keys(d));
 console.log(JSON.stringify(d).slice(0,2500));
})();
