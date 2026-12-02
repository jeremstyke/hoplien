// Page lien en bio Hoplien (hoplien.fr/@nom), chargée par 404.html. Gratuite avec une pub en bas, sans pub pour les comptes Pro.
(function(){
  var SB="https://txvrlvcxfnylnrpdrxtt.supabase.co/rest/v1/rpc/",KEY="sb_publishable_7aA-njoU5fU2ialO0ExwQQ_REHjAEIe";
  var nom=decodeURIComponent(location.pathname).replace(/^\/+|\/+$/g,"").replace(/^@/,"").toLowerCase();
  var T={bleu:["#EDF1FF","#12173A","#FFFFFF","#12173A","#2F4BFF"],nuit:["#12173A","#FFFFFF","#232A5C","#FFFFFF","#8FA2FF"],sable:["#F3EBDD","#3A2A1A","#FFFFFF","#3A2A1A","#B4572E"],menthe:["#DDF3EA","#10382A","#FFFFFF","#10382A","#1E8A5E"],rose:["#FCE4EC","#4A1530","#FFFFFF","#4A1530","#D63A7A"],noir:["#000000","#FFFFFF","#FFFFFF","#000000","#FFFFFF"]};
  function rpc(f,o){return fetch(SB+f,{method:"POST",keepalive:true,headers:{apikey:KEY,"Content-Type":"application/json"},body:JSON.stringify(o)})}
  function el(t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e}
  function page(j){
    var t=(T[j.theme]||T.bleu).slice(),x=j.perso||{},R=x.forme==="carre"?"4px":x.forme==="pilule"?"999px":"16px";
    function clair(h){var n=parseInt(h.slice(1),16);return(0.299*(n>>16)+0.587*(n>>8&255)+0.114*(n&255))>150}
    if(x.fond){t[0]=x.fond;t[1]=clair(x.fond)?"#12173A":"#FFFFFF";t[4]=x.bouton||t[1]}
    if(x.bouton){t[2]=x.bouton;t[3]=clair(x.bouton)?"#12173A":"#FFFFFF"}
    var FT=x.police==="classique"?"Georgia,'Times New Roman',serif":x.police==="ronde"?"ui-rounded,'SF Pro Rounded','Nunito',system-ui,sans-serif":"";
    var css=":root{--f:"+t[0]+";--e:"+t[1]+";--b:"+t[2]+";--bt:"+t[3]+";--a:"+t[4]+"}"+
      "html,body{margin:0;min-height:100%;background:var(--f);color:var(--e)}body{font:17px/1.5 'Atkinson Hyperlegible',system-ui,sans-serif;display:flex;flex-direction:column;align-items:center;padding:48px 18px 40px;box-sizing:border-box}"+
      ".bio{width:100%;max-width:560px;text-align:center}.av{width:104px;height:104px;border-radius:50%;object-fit:cover;display:block;margin:0 auto 16px;border:3px solid var(--a)}"+
      ".av.l{display:flex;align-items:center;justify-content:center;background:var(--a);color:var(--f);font:700 44px 'Familjen Grotesk',system-ui,sans-serif}"+
      "h1{font:700 26px/1.2 'Familjen Grotesk',system-ui,sans-serif;margin:0 0 8px;overflow-wrap:anywhere}.d{margin:0 0 26px;opacity:.82;white-space:pre-line;overflow-wrap:anywhere}"+
      (FT?"body,h1,.av.l{font-family:"+FT+"!important}":"")+".ls{list-style:none;margin:0;padding:0;display:grid;gap:14px}.ls a{display:block;padding:16px 18px;border-radius:"+R+";background:var(--b);color:var(--bt);text-decoration:none;font-weight:700;border:2px solid var(--e);box-shadow:4px 4px 0 var(--e);transition:transform .12s,box-shadow .12s;overflow-wrap:anywhere}"+
      ".ls a:hover,.ls a:focus-visible{transform:translate(-2px,-2px);box-shadow:6px 6px 0 var(--e)}.ls a:active{transform:translate(2px,2px);box-shadow:2px 2px 0 var(--e)}.ls a:focus-visible{outline:3px solid var(--a);outline-offset:3px}"+
      ".pied{margin-top:40px;font-size:14px}.pz{margin:0 auto 18px}.pz p{margin:0 0 4px;font-size:12px;opacity:.6}.pw{width:300px;height:250px;margin:0 auto}.pied a{color:var(--e);opacity:.75;text-decoration:none;font-weight:700}.pied a b{color:var(--a)}"+
      ".msg{max-width:440px;text-align:center}.msg a{color:var(--a);font-weight:700}@media(prefers-reduced-motion:reduce){.ls a{transition:none}}";
    var st=el("style");st.textContent=css;document.head.appendChild(st);
    var m=el("main","bio");
    if(j.photo){var im=el("img","av");im.src=j.photo;im.alt="";m.appendChild(im)}
    else{m.appendChild(el("div","av l",(j.titre||j.nom).trim().charAt(0).toUpperCase()))}
    m.appendChild(el("h1",null,j.titre||"@"+j.nom));
    if(j.bio)m.appendChild(el("p","d",j.bio));
    var ul=el("ul","ls");
    (j.liens||[]).forEach(function(l,i){
      if(!/^https?:\/\//i.test(l.u))return;
      var li=el("li"),a=el("a",null,l.t);a.href=l.u;a.rel="noopener nofollow ugc";
      a.addEventListener("click",function(){try{rpc("hop_bio_clic",{n:j.nom,i:i})}catch(e){}});
      li.appendChild(a);ul.appendChild(li)});
    m.appendChild(ul);
    if(!j.pro){
      var f=el("footer","pied");
      f.innerHTML='<div class="pz"><p>Publicité</p><div class="pw"><div class="pi"></div></div></div><a href="/?src=bio-'+j.nom+'">Créez votre page gratuite avec hop<b>/</b>lien</a>';
      m.appendChild(f);
      var fr=document.createElement("iframe");fr.width=300;fr.height=250;fr.title="Publicité";fr.setAttribute("scrolling","no");fr.style.border="0";fr.style.display="block";
      fr.srcdoc='<!doctype html><html><body style="margin:0"><script type="text/javascript">atOptions = {\'key\' : \'e1f6acea8321bb5e5f8ec30ef004cfff\',\'format\' : \'iframe\',\'height\' : 250,\'width\' : 300,\'params\' : {}};<\/script><script data-cfasync="false" src="https://bauval.org/22/e1f6acea8321bb5e5f8ec30ef004cfff"><\/script></body></html>';
      f.querySelector(".pi").appendChild(fr);
    }
    document.body.innerHTML="";document.body.appendChild(m);document.documentElement.className="";
    document.title=(j.titre||"@"+j.nom)+" | Hoplien";
    var md=document.querySelector('meta[name="description"]');if(md)md.content=j.bio?j.bio.slice(0,150):"Tous les liens de "+(j.titre||"@"+j.nom)+".";
    var tc=document.querySelector('meta[name="theme-color"]');if(tc)tc.content=t[0];
  }
  function info(h,p){
    var st=el("style");st.textContent="body{margin:0;background:#EDF1FF;color:#12173A;font:17px/1.5 'Atkinson Hyperlegible',system-ui,sans-serif;display:flex;justify-content:center;padding:70px 20px}.msg{max-width:440px;text-align:center}h1{font:700 26px 'Familjen Grotesk',system-ui,sans-serif;margin:0 0 10px}.msg a{display:inline-block;margin-top:14px;background:#2F4BFF;color:#fff;text-decoration:none;font-weight:700;padding:12px 18px;border-radius:12px}";
    document.head.appendChild(st);var m=el("main","msg");m.appendChild(el("h1",null,h));m.appendChild(el("p",null,p));var a=el("a",null,"Aller sur Hoplien");a.href="/";m.appendChild(a);
    document.body.innerHTML="";document.body.appendChild(m);document.documentElement.className="";document.title=h+" | Hoplien";
  }
  function go(){
    if(!/^[a-z0-9][a-z0-9._-]{1,28}[a-z0-9]$/.test(nom))return info("Cette page n'existe pas.","Vérifiez l'adresse : elle s'écrit hoplien.fr/@nom.");
    rpc("hop_bio_voir",{n:nom}).then(function(r){return r.json()}).then(function(j){
      if(j&&j.etat==="ok")page(j);
            else info("Cette page n'existe pas.","Aucune page Hoplien ne porte ce nom. Vérifiez qu'il n'y a pas d'erreur de frappe.");
    }).catch(function(){info("Petit souci de connexion.","Vérifiez votre connexion et rechargez la page.")});
  }
  if(document.body)go();else document.addEventListener("DOMContentLoaded",go);
})();
