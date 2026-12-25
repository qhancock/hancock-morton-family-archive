(async()=>{
 const body={query:'"Madeleine Justus"',pageSize:10,offsetMark:'*'};
 const r=await fetch('https://api.govinfo.gov/search?api_key=DEMO_KEY',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify(body)});
 console.log(r.status, (await r.text()).slice(0,500));
})();
