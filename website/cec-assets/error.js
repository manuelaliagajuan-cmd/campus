(() => {
  const translations=JSON.parse(document.getElementById('cec-error-translations').textContent);
  const html=document.documentElement;
  let lang=html.lang;
  if(html.dataset.explicit!=='yes'){
    try{const saved=localStorage.getItem('cec-language');if(Object.hasOwn(translations,saved))lang=saved;}catch{}
  }
  const words=translations[lang];
  html.lang=lang;html.dir=lang==='ar'?'rtl':'ltr';
  document.title=words[0]+' | CEC Alicante';
  document.querySelectorAll('[data-word]').forEach(el=>el.textContent=words[Number(el.dataset.word)]);
  document.querySelectorAll('[data-page]').forEach(el=>{
    const page=el.dataset.page,prefix=lang==='es'?'':'/'+lang;
    el.href=page==='home'?prefix+'/':page==='inscripciones'?'/inscripciones/'+(lang==='es'?'':lang+'/'):prefix+'/'+page+'/';
  });
  const button=document.getElementById('search-open'),search=document.getElementById('search'),input=document.getElementById('search-input');
  button.addEventListener('click',()=>{search.hidden=!search.hidden;button.setAttribute('aria-expanded',String(!search.hidden));if(!search.hidden)input.focus();});
  const normalize=s=>s.toLowerCase().normalize('NFD').replace(/\p{M}/gu,'').replace(/-/g,' ');
  input.addEventListener('input',()=>{
    const query=normalize(input.value.trim());let count=0;
    for(const li of document.querySelectorAll('#results li')){
      const a=li.firstElementChild;
      li.hidden=!(normalize(a.textContent+' '+a.dataset.page).includes(query));
      if(!li.hidden)count++;
    }
    document.getElementById('empty').hidden=count!==0;
  });
})();
