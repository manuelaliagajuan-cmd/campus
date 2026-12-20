const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const code=fs.readFileSync(require('node:path').join(__dirname,'../cec-assets/language.js'),'utf8');
const langs=['es','en','fr','ru','ar','hi','uk','zh-cn'];
const services=['idiomas','ingles','refuerzo-academico','alquiler-de-aulas','sobre-nosotros','contacto'];
function run(path,saved,choose,links=[]){
 let stored=saved,redirection=null,history=null;
 const url=new URL('https://cecalicante.es'+path);
 const elements=links.map(raw=>({href:new URL(raw,url).href,getAttribute:k=>k==='href'?raw:null,hasAttribute:()=>false,matches:()=>false,setAttribute(){}}));
 if(choose)elements.push({href:'/',getAttribute:()=>'/',
 hasAttribute:()=>false,matches:()=>true,dataset:{language:choose},setAttribute(){}});
 vm.runInNewContext(code,{URL,Set,location:{href:url.href,origin:url.origin,replace:x=>redirection=x},history:{replaceState:(a,b,c)=>history=c},localStorage:{getItem:()=>stored,setItem:(k,v)=>stored=v},document:{readyState:'complete',querySelectorAll:()=>elements}});
 return {stored,redirection,history,links:elements.map(e=>new URL(e.href,url).pathname+new URL(e.href,url).search+new URL(e.href,url).hash)};
}
for(const lang of langs){
 const prefix=lang==='es'?'':'/'+lang;
 for(const svc of services){
  const href=prefix+'/'+svc+'/';
  const sw=run('/'+svc+'/?utm_source=test#faq','es',lang);
  assert.equal(sw.links[0],href+'?utm_source=test&lang='+lang+'#faq');
  const select=run(sw.links[0],'es',null);
  assert.equal(select.stored,lang);
  assert.equal(select.redirection,null);
  assert.equal(select.history,href+'?utm_source=test#faq');
  const p=run('/'+svc+'/?curso=refuerzo',lang,null);
  assert.equal(p.redirection,lang==='es'?null:href+'?curso=refuerzo');
  const same=run(href,lang,null,services.map(x=>'/'+x+'/'));
  assert.equal(same.stored,lang);
  assert.deepEqual(same.links,services.map(x=>prefix+'/'+x+'/'));
 }
 const pre=run('/inscripciones/?curso=refuerzo&utm_source=flyer',lang,null);
 assert.equal(pre.redirection,lang==='es'?null:'/inscripciones/'+lang+'/?curso=refuerzo&utm_source=flyer');
 const back=run('/',lang,null);
 assert.equal(back.redirection,lang==='es'?null:prefix+'/');
}
assert.equal(run('/en/idiomas/?lang=es','en',null).redirection,'/idiomas/');
console.log('PASS: navigation, preference, switch, query, anchor, return visit in all eight languages.');
