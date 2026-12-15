// Run in a signed-in dash.cloudflare.com tab. Set window.__CFG={acc, project, patchUrl}; then paste this. Poll window.__dep.
// Keeps every file of the live production deployment, replaces/adds the patch files; _headers/_redirects/_routes.json go as form fields.
(async()=>{const C=window.__CFG,S=window.__dep={step:'start'};try{
const api=(p,o={})=>fetch('/api/v4'+p,{credentials:'include',...o}).then(r=>r.json());
const base=`/accounts/${C.acc}/pages/projects/${C.project}`;
const proj=await api(base);const liveId=proj.result.canonical_deployment.id;
const live=await api(`${base}/deployments/${liveId}`);const manifest={...live.result.files};S.liveFiles=Object.keys(manifest).length;
const patch=await fetch(C.patchUrl).then(r=>r.json());const special={};const up=[];
const hex=b=>[...new Uint8Array(b)].map(x=>x.toString(16).padStart(2,'0')).join('');
for(const [k,v] of Object.entries(patch.files)){const bytes=Uint8Array.from(atob(v),c=>c.charCodeAt(0));
 if(['_headers','_redirects','_routes.json'].includes(k)){special[k]=new TextDecoder().decode(bytes);continue}
 const ext=k.split('.').pop();const h=hex(await crypto.subtle.digest('SHA-256',bytes)).slice(0,32);
 manifest['/'+k.replace(/^\//,'')]=h;up.push({key:h,value:v,metadata:{contentType:({html:'text/html',txt:'text/plain',css:'text/css',js:'application/javascript',json:'application/json',xml:'application/xml'})[ext]||'application/octet-stream'},base64:true})}
const tok=(await api(`${base}/upload-token`)).result.jwt;const H={Authorization:'Bearer '+tok,'Content-Type':'application/json'};
const miss=await fetch('/api/v4/pages/assets/check-missing',{method:'POST',headers:H,body:JSON.stringify({hashes:up.map(u=>u.key)})}).then(r=>r.json());
const need=up.filter(u=>miss.result.includes(u.key));S.upload=need.length;
for(let i=0;i<need.length;i+=200){await fetch('/api/v4/pages/assets/upload',{method:'POST',headers:H,body:JSON.stringify(need.slice(i,i+200))})}
await fetch('/api/v4/pages/assets/upsert-hashes',{method:'POST',headers:H,body:JSON.stringify({hashes:Object.values(manifest)})});
const fd=new FormData();fd.append('manifest',JSON.stringify(manifest));fd.append('branch','main');
for(const [k,v] of Object.entries(special))fd.append(k,new Blob([v]),k);
const dep=await api(`${base}/deployments`,{method:'POST',body:fd});S.result=dep.success?dep.result.url:dep.errors;S.step='done'}catch(e){S.step='error';S.err=String(e)}})();
