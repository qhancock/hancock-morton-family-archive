(async()=>{
 const q=[{fieldsNames:["first_name_search_en"],valueToSearch:"",searchType:"yvSynonym",useLang:false,queryOperator:1},{fieldsNames:["last_name_search_en","maiden_name_search_en"],valueToSearch:"Schonberger",searchType:"yvSynonym",useLang:false,queryOperator:1},{fieldsNames:["place_birth_search_en","place_war_search_en","place_death_search_en","place_permanent_search_en"],valueToSearch:"Oradea",searchType:"yvSynonym",useLang:false,queryOperator:1}];
 for(const tab of ['victim','submitter','other']){
  const r=await fetch('https://collections.yadvashem.org/api/Search/BuidSpesificResultsQuery?tabName='+tab,{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify(q)});
  const t=await r.text(); console.log('\n###',tab,r.status,t.slice(0,2000));
 }
})();
