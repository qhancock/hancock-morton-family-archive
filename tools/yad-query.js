(async()=>{
 const body={queryOperator:0,filters:{logicOperator:0,filters:[{fieldName:"data_bank",filterType:0,filterOperator:0,values:["names"]}]},currentTab:{id:"tab_type",value:"names"}};
 for(const val of ['Schonberger','Schönberger','Magda Schonberger']){
  const u='https://collections.yadvashem.org/api/Search/GetDataResultsQuery?valueToSearch='+encodeURIComponent(val)+'&pageNumber=1&pageSize=50&lang=en&cardType=namesCard&tabName=victim';
  const r=await fetch(u,{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify(body)});
  const t=await r.text(); console.log('\n###',val,r.status,t.slice(0,2500));
 }
})();
