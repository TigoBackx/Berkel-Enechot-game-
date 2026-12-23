// Slotpagina: wachtwoord -> sleutel. De sleutel blijft op dit apparaat en is niet uit te lezen.
const $=i=>document.getElementById(i),zeg=t=>{$('st').textContent=t},wacht=ms=>new Promise(r=>setTimeout(r,ms));
const los=navigator.standalone===true||matchMedia('(display-mode:standalone),(display-mode:fullscreen)').matches,ios=/iPhone|iPad|iPod/.test(navigator.userAgent)||navigator.platform=='MacIntel'&&navigator.maxTouchPoints>1;
const bak=(m,f)=>new Promise((g,n)=>{const r=indexedDB.open('berkel-slot',1);r.onupgradeneeded=()=>r.result.createObjectStore('s');r.onerror=()=>n(r.error);r.onsuccess=()=>{const d=r.result,t=d.transaction('s',m),q=f(t.objectStore('s'));t.oncomplete=()=>{d.close();g(q.result)};t.onerror=()=>{d.close();n(t.error)}}});
const u8=s=>Uint8Array.from(atob(s),c=>c.charCodeAt(0));
const teller=()=>{const n=+(sessionStorage.getItem('slot')||0)+1;sessionStorage.setItem('slot',n);return n};
async function klaar(){const r=await navigator.serviceWorker.ready;for(let i=0;i<50&&!navigator.serviceWorker.controller;i++)await wacht(100);return r}
(async()=>{
  if(!('serviceWorker'in navigator)||!window.crypto?.subtle||!window.indexedDB){zeg('Dit werkt niet in een privévenster of oude browser. Open de link in een gewoon venster van Safari, Chrome of Edge.');return}
  if(ios&&!los)$('ip').hidden=false;
  try{await navigator.serviceWorker.register('sw.js',{updateViaCache:'none'});
    if(await bak('readonly',s=>s.get('k')).catch(()=>null)){if(teller()<=2){zeg('Openen…');await klaar();location.reload();return}
      // sleutel past niet meer (nieuw wachtwoord) of er is geen internet
      zeg(navigator.onLine?'Het wachtwoord is veranderd. Vul het nieuwe in.':'Je hebt geen internet. Probeer het straks opnieuw.')}
  }catch(e){console.error(e);zeg('Openen lukt niet: '+e.message);return}
  $('f').hidden=false;$('w').focus({preventScroll:true});
  $('f').onsubmit=async e=>{e.preventDefault();const w=$('w').value.normalize('NFKD').toLowerCase().trim().replace(/[\s\-–—_.]+/g,'-');if(!w)return;$('k').disabled=true;zeg('Even kijken…');await wacht(30);
    try{const s=await(await fetch('slot.json',{cache:'no-store'})).json(),b=await crypto.subtle.importKey('raw',new TextEncoder().encode(w),'PBKDF2',false,['deriveKey']),k=await crypto.subtle.deriveKey({name:'PBKDF2',hash:'SHA-256',salt:u8(s.zout),iterations:s.rondes},b,{name:'AES-GCM',length:256},false,['decrypt']);
      let r;try{r=await crypto.subtle.decrypt({name:'AES-GCM',iv:u8(s.iv)},k,u8(s.sleutel))}catch{zeg('Dit wachtwoord klopt niet. Let op de spelling en de streepjes.');$('k').disabled=false;$('w').select();return}
      const d=await crypto.subtle.importKey('raw',r,'AES-GCM',false,['decrypt']);await bak('readwrite',q=>q.put(d,'k'));sessionStorage.removeItem('slot');zeg('Klopt! Het spel wordt geopend…');await klaar();location.reload()}
    catch(x){console.error(x);zeg('Lukt niet: '+x.message+'. Heb je internet?');$('k').disabled=false}}
})();
