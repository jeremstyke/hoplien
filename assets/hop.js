// Hoplien : outil de création, compte, signalement, QR code
(function(){
var API="https://txvrlvcxfnylnrpdrxtt.supabase.co/functions/v1/hop";
var SB="https://txvrlvcxfnylnrpdrxtt.supabase.co/rest/v1/vcs_hits",KEY="sb_publishable_7aA-njoU5fU2ialO0ExwQQ_REHjAEIe";
var $=function(i){return document.getElementById(i)};
function ls(k,v){try{if(v===undefined)return localStorage.getItem(k);if(v===null)localStorage.removeItem(k);else localStorage.setItem(k,v)}catch(e){return null}}
function esc(x){return String(x==null?"":x).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})}
function post(o){return fetch(API,{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(o)}).then(function(r){return r.json().then(function(j){j._s=r.status;return j})})}
function toast(t){var x=$("toast");if(!x)return;x.textContent=t;x.classList.add("on");clearTimeout(toast.t);toast.t=setTimeout(function(){x.classList.remove("on")},1800)}
function copier(txt,b){if(navigator.clipboard)navigator.clipboard.writeText(txt).then(function(){if(b)b.textContent="Copié";toast("Lien copié")});else{window.prompt("Copiez le lien :",txt)}}
function liens(){try{return JSON.parse(ls("hop_liens")||"[]")}catch(e){return[]}}
// Mesure d'audience anonyme
var vid=ls("aff_vid");if(!vid){vid=Math.random().toString(36).slice(2,12);ls("aff_vid",vid)}
function hit(kind,target){if(/bot|crawl|spider|headless|lighthouse/i.test(navigator.userAgent)||ls("aff_moi")==="1")return;var ref=document.referrer?(document.referrer.indexOf(location.host)>-1?"interne":document.referrer.split("/")[2]||""):"";try{fetch(SB,{method:"POST",keepalive:true,headers:{apikey:KEY,Authorization:"Bearer "+KEY,"Content-Type":"application/json",Prefer:"return=minimal"},body:JSON.stringify({site:"hop",kind:kind,path:location.pathname.slice(0,290),ref:ref.slice(0,290),dev:/Mobi|Android|iPhone/i.test(navigator.userAgent)?"mobile":"desktop",vid:vid,target:(target||"").slice(0,290)})})}catch(e){}}
if(/[?&]moi=1/.test(location.search))ls("aff_moi","1");
hit("view");
window.hopHit=hit;

// QR code réel (bibliothèque qrcode-generator) avec mention hoplien.fr dessous, et logo au centre (compte gratuit)
var logoImg=null,dernierQR=null;
function chargerLogo(src){return new Promise(function(ok){if(!src){logoImg=null;return ok()}var i=new Image();i.onload=function(){logoImg=i;ok()};i.onerror=function(){logoImg=null;ok()};i.src=src})}
function dessinerQR(cv,txt){
  dernierQR=[cv,txt];
  var q=qrcode(0,logoImg?"H":"M");q.addData(txt);q.make();var n=q.getModuleCount(),t=8,m=4*t,pied=34;
  cv.width=n*t+2*m;cv.height=n*t+2*m+pied;var c=cv.getContext("2d");
  c.fillStyle="#fff";c.fillRect(0,0,cv.width,cv.height);c.fillStyle="#12173A";
  for(var y=0;y<n;y++)for(var x=0;x<n;x++)if(q.isDark(y,x))c.fillRect(m+x*t,m+y*t,t,t);
  if(logoImg){
    var cote=Math.round(n*t*0.22),cx=m+n*t/2,cy=m+n*t/2,pad=Math.round(t*0.8),r=Math.min(logoImg.width/logoImg.height,4),lw=r>=1?cote:cote*r,lh=r>=1?cote/r:cote;
    c.fillStyle="#fff";c.beginPath();if(c.roundRect)c.roundRect(cx-lw/2-pad,cy-lh/2-pad,lw+2*pad,lh+2*pad,t);else c.rect(cx-lw/2-pad,cy-lh/2-pad,lw+2*pad,lh+2*pad);c.fill();
    c.drawImage(logoImg,cx-lw/2,cy-lh/2,lw,lh);
  }
  c.font="bold 18px Arial,sans-serif";c.textAlign="center";c.fillStyle="#2F4BFF";c.fillText("Créé avec hoplien.fr",cv.width/2,cv.height-16);
}
if(LOGO_PRO&&ls("hop_logo"))chargerLogo(ls("hop_logo")).then(function(){if(dernierQR)dessinerQR(dernierQR[0],dernierQR[1])});
// Bloc « Ajouter mon logo » sous un QR code
// Réservé à l'offre Pro (compte Pro) et au compte de Jérémy
var LOGO_PRO=(function(){try{var s=(ls("hop_t")||"").split(".")[0].replace(/-/g,"+").replace(/_/g,"/");return decodeURIComponent(escape(atob(s)))==="juryjeremy@gmail.com"||ls("hop_pro")==="1"}catch(e){return false}})();
function logoUI(parent,redessiner){
  if(!LOGO_PRO||!parent||parent.querySelector(".qr-logo"))return;
  var d=document.createElement("div");d.className="qr-logo";parent.appendChild(d);
  function maj(){
    if(!ls("hop_t")){d.innerHTML='<a href="/compte/">Mettre votre logo au centre du QR code</a> <span>(compte gratuit)</span>';return}
    d.innerHTML='<label class="qr-logo-btn">'+(ls("hop_logo")?"Changer mon logo":"Ajouter mon logo")+'<input type="file" accept="image/png,image/jpeg,image/webp,image/svg+xml" hidden></label>'+(ls("hop_logo")?' <button type="button" class="qr-logo-btn" data-x="1">Retirer</button>':'');
    var inp=d.querySelector("input");
    inp.onchange=function(){var f=inp.files&&inp.files[0];if(!f)return;if(f.size>5e6){toast("Image trop lourde (5 Mo maximum)");return}
      var rd=new FileReader();rd.onload=function(){var im=new Image();im.onload=function(){
        var s=Math.min(1,256/Math.max(im.width,im.height)),cv=document.createElement("canvas");cv.width=Math.max(1,Math.round(im.width*s));cv.height=Math.max(1,Math.round(im.height*s));
        cv.getContext("2d").drawImage(im,0,0,cv.width,cv.height);var u=cv.toDataURL("image/png");ls("hop_logo",u);
        chargerLogo(u).then(function(){redessiner();maj();toast("Logo ajouté au QR code");hit("qr","logo")})};
        im.onerror=function(){toast("Cette image ne peut pas être lue")};im.src=rd.result};rd.readAsDataURL(f)};
    var x=d.querySelector("[data-x]");if(x)x.onclick=function(){ls("hop_logo",null);chargerLogo(null).then(function(){redessiner();maj()})};
  }
  maj();
}

// Accueil : création d'un lien
var f=$("f");
if(f){
  var court="";
  function mesLiens(){
    var L=liens(),box=$("mes");if(!box)return;
    if(!L.length){box.classList.add("cache");return}
    box.classList.remove("cache");var ul=$("mes-l");ul.innerHTML="";
    L.slice(0,5).forEach(function(x){var li=document.createElement("li");li.innerHTML='<span><b>hoplien.fr/'+esc(x.code)+'</b> '+esc(x.url)+'</span><button class="btn petit clair" type="button">Copier</button>';li.querySelector("button").onclick=function(){copier("https://hoplien.fr/"+x.code,this)};ul.appendChild(li)});
  }
  mesLiens();
  var pre=/[?&]u=([^&]+)/.exec(location.search)||/[?&]x=([^&]+)/.exec(location.search);if(pre){try{var pv=decodeURIComponent(pre[1].replace(/\+/g," "));var pm=/https?:\/\/\S+/.exec(pv);$("url").value=pm?pm[0]:pv;setTimeout(function(){f.requestSubmit?f.requestSubmit():f.onsubmit({preventDefault:function(){}})},50)}catch(e){}if(history.replaceState)history.replaceState(null,"",location.pathname)}
  var connecte=!!ls("hop_t");
  if(connecte){var cc=$("cta-compte");if(cc)cc.innerHTML='Connecté : vos liens et leurs clics sont dans <a href="compte/">votre compte</a>.';$("perso-info").textContent="Lettres, chiffres et tirets. Laissez vide pour un lien au hasard."}
  else{$("alias").disabled=true;$("perso").classList.add("off")}
  $("alias").oninput=function(){var v=this.value.normalize("NFD").replace(/[\u0300-\u036f]/g,"").toLowerCase().replace(/[\s_]+/g,"-").replace(/[^a-z0-9-]/g,"").replace(/-+/g,"-");if(v!==this.value)this.value=v};
  var MSG={vide:"Collez d'abord un lien.",long:"Ce lien est trop long (2000 caractères maximum).",invalide:"Ce lien n'a pas l'air valide. Vérifiez qu'il ressemble à site.fr/page.",protocole:"Seuls les liens qui commencent par http ou https sont acceptés.",identifiants:"Ce lien contient un identifiant ou un mot de passe : retirez-le.",raccourcisseur:"Ce lien est déjà un lien raccourci. Collez plutôt le lien d'origine.",boucle:"Ce lien est déjà un lien Hoplien.",interdit:"Ce site n'est pas accepté sur Hoplien.",dangereux:"Ce lien mène vers un site signalé comme dangereux. Nous ne pouvons pas le raccourcir.",limite:"Vous avez créé beaucoup de liens d'un coup. Réessayez dans une heure.",compte:"Connectez-vous pour choisir un nom personnalisé.",alias:"Ce nom n'est pas valide : 3 à 40 caractères, lettres, chiffres et tirets.",reserve:"Ce nom est réservé par Hoplien. Essayez une variante.",pris:"Ce nom est déjà pris. Essayez une variante, par exemple en ajoutant l'année.",serveur:"Petit souci de notre côté. Réessayez dans un instant."};
  f.onsubmit=function(e){
    e.preventDefault();var v=$("url").value.trim(),bt=f.querySelector("button");$("err").textContent="";
    if(!v){$("err").textContent=MSG.vide;return}
    bt.disabled=true;bt.textContent="Hop...";
    var al=$("alias").value.replace(/^-+|-+$/g,"");post({action:"creer",url:v,t:ls("hop_t")||undefined,alias:al||undefined}).then(function(j){
      bt.disabled=false;bt.textContent="Raccourcir";
      if(!j.ok){$("err").textContent=MSG[j.raison]||MSG.serveur;return}
      court=j.court;
      if(j.cle){var L=liens().filter(function(x){return x.code!==j.code});L.unshift({code:j.code,cle:j.cle,url:j.url,ts:Date.now()});ls("hop_liens",JSON.stringify(L.slice(0,100)))}
      $("r-long").textContent=j.url;$("r-court").textContent=court.replace(/^https:\/\//,"");
      var g=j.url.replace(/^https?:\/\//,"").length-court.replace(/^https:\/\//,"").length;
      $("r-gain").textContent=g>0?g+" caractères en moins":"Votre lien court est prêt";
      var r=$("res");r.classList.remove("on");void r.offsetWidth;r.classList.add("on");
      $("qr").classList.remove("on");$("copier").textContent="Copier";
      $("alias").value="";mesLiens();hit("creer",j.code);
    }).catch(function(){bt.disabled=false;bt.textContent="Raccourcir";$("err").textContent="Pas de connexion. Vérifiez votre réseau et réessayez."});
  };
  $("copier").onclick=function(){copier(court,this);hit("copie")};
  $("voirqr").onclick=function(){var q=$("qr");q.classList.toggle("on");if(q.classList.contains("on")){dessinerQR($("cv"),court);hit("qr");logoUI(q.querySelector("div"),function(){dessinerQR($("cv"),court)})}};
  $("dlqr").onclick=function(){var a=document.createElement("a");a.download="qr-"+court.split("/").pop()+".png";a.href=$("cv").toDataURL("image/png");a.click()};
}

// Signalement
var sg=$("sig");
if(sg){var hc=location.hash.replace(/^#/,"");if(/^[a-z0-9-]{3,40}$/.test(hc))sg.querySelector("input").value="hoplien.fr/"+hc;sg.onsubmit=function(e){e.preventDefault();var c=sg.querySelector("input").value.trim(),mo=sg.querySelector("[name=motif]"),msg=$("sig-msg");
  post({action:"signaler",code:c,motif:mo?mo.value:""}).then(function(j){msg.textContent=j.ok?"Merci, le lien sera examiné rapidement.":j.raison==="inconnu"?"Ce lien Hoplien n'existe pas.":j.raison==="code"?"Collez un lien du type hoplien.fr/ab3k9.":j.raison==="limite"?"Trop de signalements depuis votre connexion, réessayez plus tard.":"Le signalement n'a pas marché, réessayez."}).catch(function(){msg.textContent="Pas de connexion, réessayez."})}}

// Compte
var cpt=$("compte");
if(cpt){
  var DONNEES=[],emCo="";
  function vueConnexion(){$("v-co").classList.remove("cache");$("v-moi").classList.add("cache");etape(1)}
  function etape(n){$("et1").classList.toggle("on",n===1);$("et2").classList.toggle("on",n===2);$("et1").classList.toggle("fait",n===2);$("co-f").classList.toggle("cache",n!==1);$("code-f").classList.toggle("cache",n!==2)}
  function jour(i){return new Date(Date.now()-i*864e5).toISOString().slice(0,10)}
  function nb(n){return Number(n||0).toLocaleString("fr-FR")}
  function hote(u){try{return new URL(u).hostname.replace(/^www\./,"")}catch(e){return u}}
  function quand(iso){var d=new Date(iso),j=Math.floor((Date.now()-d.getTime())/864e5);return j<1?"aujourd'hui":j<2?"hier":j<30?"il y a "+j+" jours":"le "+d.toLocaleDateString("fr-FR",{day:"numeric",month:"short",year:"numeric"})}
  function spark(j){var h="",max=1,v=[];for(var i=13;i>=0;i--){var x=j[jour(i)]||0;v.push(x);if(x>max)max=x}v.forEach(function(x){h+='<i style="height:'+Math.max(6,Math.round(x/max*100))+'%" title="'+x+' clic'+(x>1?"s":"")+'"></i>'});return h}
  function graph(liens){
    var tot=[],max=1,somme=0;for(var i=29;i>=0;i--){var k=jour(i),s=0;liens.forEach(function(l){s+=(l.jours||{})[k]||0});tot.push([k,s]);somme+=s;if(s>max)max=s}
    $("g30").innerHTML=tot.map(function(p){var d=new Date(p[0]);return '<div class="b30" title="'+d.toLocaleDateString("fr-FR",{day:"numeric",month:"long"})+" : "+p[1]+' clic'+(p[1]>1?"s":"")+'"><i style="height:'+(p[1]?Math.max(4,Math.round(p[1]/max*100)):0)+'%"></i></div>'}).join("");
    $("g-tot").textContent=nb(somme)+" clic"+(somme>1?"s":"");
    $("g-debut").textContent=new Date(tot[0][0]).toLocaleDateString("fr-FR",{day:"numeric",month:"short"});
  }
  function chiffres(liens){
    var tot=0,s7=0,top=null;liens.forEach(function(l){tot+=l.clicks;for(var i=0;i<7;i++)s7+=(l.jours||{})[jour(i)]||0;if(!top||l.clicks>top.clicks)top=l});
    $("k-liens").textContent=nb(liens.length);$("k-clics").textContent=nb(tot);$("k-7j").textContent=nb(s7);
    $("k-top").textContent=top&&top.clicks?"/"+top.code:"-";
  }
  function liste(){
    var q=$("filtre").value.trim().toLowerCase(),ul=$("moi-l"),L=DONNEES.slice();
    if($("tri").value==="clics")L.sort(function(a,b){return b.clicks-a.clicks});
    if(q)L=L.filter(function(l){return(l.code+" "+l.url).toLowerCase().indexOf(q)>-1});
    ul.innerHTML="";
    if(!DONNEES.length){ul.innerHTML='<li class="tb-vide"><b>Aucun lien pour l\'instant.</b><span>Vos liens apparaîtront ici avec leurs clics, jour par jour.</span><a class="btn" href="../">Créer mon premier lien</a></li>';return}
    if(!L.length){ul.innerHTML='<li class="tb-vide"><span>Aucun lien ne correspond à cette recherche.</span></li>';return}
    L.forEach(function(l){var li=document.createElement("li");li.className="tb-lien";var h=hote(l.url);
      li.innerHTML='<div class="tl-ico"><img src="https://www.google.com/s2/favicons?sz=64&domain='+encodeURIComponent(h)+'" alt="" width="22" height="22" loading="lazy"></div>'+
        '<div class="tl-txt"><a class="tl-court" href="https://hoplien.fr/'+esc(l.code)+'" target="_blank" rel="noopener">hoplien.fr/'+esc(l.code)+'</a>'+(l.statut!=="ok"?' <em class="bl">bloqué</em>':'')+'<span class="tl-dest" title="'+esc(l.url)+'">'+esc(l.url)+'</span><span class="tl-date">Créé '+quand(l.created_at)+'</span></div>'+
        '<div class="tl-stat"><strong>'+nb(l.clicks)+'</strong><span>clic'+(l.clicks>1?"s":"")+'</span><div class="mini" aria-hidden="true">'+spark(l.jours||{})+'</div></div>'+
        '<div class="tl-act"><button class="ic c4" type="button">Stats</button><button class="ic c1" type="button">Copier</button><button class="ic c3" type="button">QR code</button><button class="ic ic-sup c2" type="button" aria-label="Supprimer ce lien">Supprimer</button></div>';
      li.querySelector("img").onerror=function(){this.style.visibility="hidden"};
      li.querySelector(".c1").onclick=function(){copier("https://hoplien.fr/"+l.code,this)};
      li.querySelector(".c4").onclick=function(){statsLien(l)};
      li.querySelector(".c3").onclick=function(){$("qr-t").textContent="hoplien.fr/"+l.code;dessinerQR($("qr-cv"),"https://hoplien.fr/"+l.code);$("qr-m").classList.remove("cache");$("qr-m").dataset.code=l.code;logoUI($("qr-m").querySelector(".qr-boite"),function(){dessinerQR($("qr-cv"),"https://hoplien.fr/"+$("qr-m").dataset.code)});$("qr-x").focus()};
      li.querySelector(".c2").onclick=function(){var b=this;if(b.dataset.ok!=="1"){b.dataset.ok="1";b.textContent="Confirmer";b.classList.add("arme");setTimeout(function(){b.dataset.ok="";b.textContent="Supprimer";b.classList.remove("arme")},4000);return}
        post({action:"supprimer",t:ls("hop_t"),code:l.code}).then(function(j){if(j&&j.liens){DONNEES=j.liens;tout()}else{DONNEES=DONNEES.filter(function(x){return x.code!==l.code});tout()}toast("Lien supprimé")})};
      ul.appendChild(li)});
  }
  function tout(){chiffres(DONNEES);graph(DONNEES);liste()}
  // Newsletter depuis le compte : inscription en un clic (adresse déjà vérifiée)
  function nlCompte(on){var z=$("tb-nl");if(!z)return;z.classList.remove("cache");z.classList.toggle("inscrit",on);
    $("tb-nl-t").innerHTML=on?"Vous recevez les nouveautés Hoplien.":"<b>Recevoir les nouveautés Hoplien ?</b> Nouvelles fonctions et astuces, 2 e-mails par mois au maximum.";
    var b=$("tb-nl-b");b.textContent=on?"Se désinscrire":"Oui, je m'inscris";b.className=on?"btn petit clair":"btn petit";
    b.onclick=function(){b.disabled=true;post({action:"nl_compte",t:ls("hop_t"),on:!on}).then(function(j){b.disabled=false;if(j.ok){nlCompte(j.nl);toast(j.nl?"Inscription confirmée":"Vous êtes désinscrit");if(j.nl)hit("lead","newsletter")}}).catch(function(){b.disabled=false})}}
  // Statistiques détaillées (Pro) : 12 mois, sources, appareils
  var NOMS_SRC={direct:"Accès direct",facebook:"Facebook",instagram:"Instagram",x:"X (Twitter)",linkedin:"LinkedIn",youtube:"YouTube",tiktok:"TikTok",pinterest:"Pinterest",whatsapp:"WhatsApp",telegram:"Telegram",google:"Google",moteur:"Autres moteurs",email:"E-mail"};
  var SP=null;
  function statsPro(pro){var z=$("pro-stats");if(!z)return;
    if(!pro){z.innerHTML='<div class="tp-promo"><p><b>Statistiques détaillées</b><span class="badge-pro">PRO</span><br>D\'où viennent vos clics, mobile ou ordinateur, évolution sur 12 mois.</p><a class="btn" href="../pro/">Découvrir Hoplien Pro</a></div>';return}
    PRO=true;chargerSP().then(function(sp){if(!sp){z.innerHTML="";return}
      var opts='<option value="">Tous mes liens</option>'+DONNEES.map(function(l){return'<option value="'+esc(l.code)+'">/'+esc(l.code)+'</option>'}).join("");
      z.innerHTML='<div class="tp-t"><h2>Statistiques détaillées<span class="badge-pro">PRO</span></h2><select id="tp-sel" aria-label="Choisir un lien">'+opts+'</select></div><div id="tp-corps"></div><p class="tp-note">Sources et appareils comptés depuis le 28 novembre 2026.</p>';
      $("tp-sel").onchange=dessinerSP;dessinerSP()}).catch(function(){z.innerHTML=""})}
  $("st-x").onclick=function(){$("st-m").classList.add("cache")};$("st-m").onclick=function(e){if(e.target===this)this.classList.add("cache")};
  var PAYS={"Europe/Paris":"France","Europe/Brussels":"Belgique","Europe/Zurich":"Suisse","Europe/Luxembourg":"Luxembourg","Europe/Monaco":"Monaco","America/Montreal":"Canada","America/Toronto":"Canada","America/Vancouver":"Canada","Africa/Casablanca":"Maroc","Africa/Algiers":"Algérie","Africa/Tunis":"Tunisie","Africa/Dakar":"Sénégal","Africa/Abidjan":"Côte d'Ivoire","Africa/Douala":"Cameroun","Indian/Reunion":"La Réunion","America/Guadeloupe":"Guadeloupe","America/Martinique":"Martinique","America/Cayenne":"Guyane","Pacific/Noumea":"Nouvelle-Calédonie","Pacific/Tahiti":"Polynésie","Indian/Mayotte":"Mayotte","Europe/London":"Royaume-Uni","Europe/Madrid":"Espagne","Europe/Berlin":"Allemagne","Europe/Rome":"Italie","Europe/Lisbon":"Portugal","Europe/Amsterdam":"Pays-Bas","America/New_York":"États-Unis","America/Chicago":"États-Unis","America/Los_Angeles":"États-Unis","America/Denver":"États-Unis"};
  var NOMS_OS={iphone:"iPhone / iPad",android:"Android",windows:"Windows",mac:"Mac",linux:"Linux",autre:"Autre"};
  function cumul(code){var R={mois:{},jours:{},src:{},dev:{},tz:{},heure:{},os:{}};Object.keys(SP||{}).forEach(function(k){if(code&&k!==code)return;var o=SP[k];Object.keys(R).forEach(function(t){Object.keys(o[t]||{}).forEach(function(x){R[t][x]=(R[t][x]||0)+o[t][x]})})});return R}
  function barresListe(O,noms,max){var L=Object.keys(O).map(function(k){return[k,O[k]]}).sort(function(a,b){return b[1]-a[1]}).slice(0,max||8);
    return L.length?'<ul class="tp-src">'+L.map(function(x){return'<li><span>'+esc((noms&&noms[x[0]])||x[0])+'</span><em style="width:'+Math.max(4,Math.round(x[1]/L[0][1]*100))+'%"></em><b>'+nb(x[1])+'</b></li>'}).join("")+'</ul>':'<p class="tp-note">Pas encore de données.</p>'}
  function blocsDetail(code){var R=cumul(code);
    var mois=[],d=new Date();d.setDate(1);for(var i=11;i>=0;i--){var x=new Date(d.getFullYear(),d.getMonth()-i,1);mois.push([x.getFullYear()+"-"+String(x.getMonth()+1).padStart(2,"0"),x.toLocaleDateString("fr-FR",{month:"short"}).replace(".","")])}
    var mx=1;mois.forEach(function(m){if((R.mois[m[0]]||0)>mx)mx=R.mois[m[0]]});
    var b12=mois.map(function(m){var v=R.mois[m[0]]||0;return'<div title="'+m[1]+" : "+v+' clic'+(v>1?"s":"")+'"><b class="z"><i style="height:'+(v?Math.max(3,Math.round(v/mx*100)):0)+'%"></i></b><span>'+m[1]+'</span></div>'}).join("");
    var tm=(R.dev.mobile||0)+(R.dev.ordinateur||0)+(R.dev.inconnu||0),pc=function(n){return tm?Math.round(n/tm*100)+" %":"-"};
    var pays={};Object.keys(R.tz).forEach(function(z){var p=PAYS[z]||(z.split("/")[0]==="Europe"?"Autre pays d'Europe":z.split("/")[0]==="Africa"?"Afrique (autre)":z.split("/")[0]==="America"?"Amériques (autre)":"Autre");pays[p]=(pays[p]||0)+R.tz[z]});
    var hm=1,h24="";for(var h=0;h<24;h++)if((R.heure[h]||0)>hm)hm=R.heure[h];for(h=0;h<24;h++){var v=R.heure[h]||0;h24+='<i title="'+h+' h : '+v+' clic'+(v>1?"s":"")+'" style="height:'+(v?Math.max(4,Math.round(v/hm*100)):0)+'%"></i>'}
    var js=["dim.","lun.","mar.","mer.","jeu.","ven.","sam."],jw={};Object.keys(R.jours).forEach(function(k){var w=js[new Date(k+"T12:00:00").getDay()];jw[w]=(jw[w]||0)+R.jours[k]});
    var jwo={};["lun.","mar.","mer.","jeu.","ven.","sam.","dim."].forEach(function(k){if(jw[k])jwo[k]=jw[k]});
    return '<div class="tp-grille"><div><h3>Clics par mois</h3><div class="b12">'+b12+'</div></div><div><h3>D\'où viennent les clics</h3>'+barresListe(R.src,NOMS_SRC)+'<div class="tp-dev"><div><strong>'+pc(R.dev.mobile||0)+'</strong>Mobile</div><div><strong>'+pc(R.dev.ordinateur||0)+'</strong>Ordinateur</div></div></div></div>'+
      '<div class="tp-grille st-sec"><div><h3>Pays (d\'après le fuseau horaire)</h3>'+barresListe(pays)+'</div><div><h3>Systèmes</h3>'+barresListe(R.os,NOMS_OS)+'</div></div>'+
      '<div class="tp-grille st-sec"><div><h3>Heure des clics</h3><div class="b24">'+h24+'</div><div class="b24-l"><span>0 h</span><span>6 h</span><span>12 h</span><span>18 h</span><span>23 h</span></div></div><div><h3>Jours de la semaine</h3>'+barresListe(jwo,null,7)+'</div></div>'+
      '<p class="tp-note"><button class="btn petit clair" type="button" data-csv="'+esc(code||"")+'">Exporter les clics (CSV)</button></p>'}
  function exportCSV(code){var lignes=["lien;jour;clics"];Object.keys(SP||{}).forEach(function(k){if(code&&k!==code)return;Object.keys(SP[k].jours||{}).sort().forEach(function(d){lignes.push("hoplien.fr/"+k+";"+d+";"+SP[k].jours[d])})});
    var a=document.createElement("a");a.href=URL.createObjectURL(new Blob(["﻿"+lignes.join("\n")],{type:"text/csv"}));a.download="hoplien-"+(code||"tous")+".csv";a.click()}
  document.addEventListener("click",function(e){var b=e.target.closest&&e.target.closest("[data-csv]");if(b)exportCSV(b.getAttribute("data-csv"))});
  function dessinerSP(){$("tp-corps").innerHTML=blocsDetail($("tp-sel").value)}
  var PRO=false;
  function chargerSP(){return SP?Promise.resolve(SP):post({action:"stats_pro",t:ls("hop_t")}).then(function(j){if(j.ok)SP=j.liens||{};return SP})}
  // Statistiques d'un lien : pour tous (30 jours), très détaillées en Pro
  function statsLien(l){$("st-t").textContent="hoplien.fr/"+l.code;var j=l.jours||{},max=1,b="",t30=0;
    for(var i=29;i>=0;i--){var v=j[jour(i)]||0;t30+=v;if(v>max)max=v}
    for(i=29;i>=0;i--){var k=jour(i),v2=j[k]||0;b+='<i title="'+new Date(k).toLocaleDateString("fr-FR",{day:"numeric",month:"short"})+" : "+v2+'" style="height:'+(v2?Math.max(4,Math.round(v2/max*100)):0)+'%"></i>'}
    var base='<p class="tl-dest" style="margin:0 0 12px">'+esc(l.url)+'</p><div class="st-k"><div><strong>'+nb(l.clicks)+'</strong>Clics au total</div><div><strong>'+nb(t30)+'</strong>Sur 30 jours</div><div><strong>'+(l.last_click?quand(l.last_click):"-")+'</strong>Dernier clic</div></div><h3 style="font-size:15px;margin:0 0 8px;color:var(--gris)">Clics des 30 derniers jours</h3><div class="b30s">'+b+'</div>';
    if(!PRO)base='<p class="tl-dest" style="margin:0 0 6px">'+esc(l.url)+'</p><p style="margin:0">'+nb(l.clicks)+' clic'+(l.clicks>1?"s":"")+' au total.</p>';
    $("st-c").innerHTML=base+(PRO?'<p class="tp-note">Chargement des statistiques détaillées...</p>':'<div class="st-promo"><p><b>Les statistiques de chaque lien sont réservées à Hoplien Pro.</b></p><p><b>Statistiques détaillées</b><span class="badge-pro">PRO</span><br>Réseaux sociaux et sites d\'où viennent les clics, pays, heures, mobile ou ordinateur, systèmes, 12 mois et export CSV.</p><a class="btn petit" href="../pro/">Découvrir Hoplien Pro</a></div>');
    $("st-m").classList.remove("cache");$("st-x").focus();
    if(PRO)chargerSP().then(function(){$("st-c").innerHTML=base+'<div class="st-sec">'+blocsDetail(l.code)+'</div>'})}
  function charger(){
    var t=ls("hop_t");if(!t){vueConnexion();return}
    $("v-moi").classList.remove("cache");$("v-co").classList.add("cache");$("moi-l").innerHTML='<li class="tb-vide"><span>Chargement de vos liens...</span></li>';
    post({action:"moi",t:t,liens:liens().map(function(x){return{code:x.code,cle:x.cle}})}).then(function(j){
      if(!j.ok){ls("hop_t",null);ls("hop_pro",null);vueConnexion();$("co-msg").textContent="Votre connexion a expiré. Recevez un nouveau code.";return}
      ls("hop_pro",j.pro?"1":null);if(j.pro)LOGO_PRO=true;
      if(ls("hop_suite")==="pro"){ls("hop_suite",null);location.href="/pro/#payer";return}
      $("moi-email").textContent="Connecté avec "+j.email+(j.pro?" · Hoplien Pro actif":"");DONNEES=j.liens||[];tout();statsPro(j.pro||LOGO_PRO);nlCompte(!!j.nl);aboCompte(j);
    }).catch(function(){$("moi-l").innerHTML='<li class="tb-vide"><span>Pas de connexion, rechargez la page.</span></li>'});
  }
  $("filtre").oninput=liste;$("tri").onchange=liste;
  $("qr-x").onclick=function(){$("qr-m").classList.add("cache")};
  $("qr-m").onclick=function(e){if(e.target===this)this.classList.add("cache")};
  document.addEventListener("keydown",function(e){if(e.key==="Escape")$("qr-m").classList.add("cache")});
  $("qr-dl").onclick=function(){var a=document.createElement("a");a.download="qr-"+$("qr-m").dataset.code+".png";a.href=$("qr-cv").toDataURL("image/png");a.click()};
  $("co-f").onsubmit=function(e){e.preventDefault();var em=$("co-email").value.trim().toLowerCase(),b=this.querySelector("button"),m=$("co-msg");
    if(!/^[^\s@]+@[^\s@]+\.[a-z]{2,}$/i.test(em)){m.textContent="Cette adresse n'a pas l'air valide.";return}
    b.disabled=true;b.textContent="Envoi...";
    post({action:"connexion",email:em}).then(function(j){b.disabled=false;b.textContent="Recevoir mon code";
      if(j.ok){emCo=em;m.textContent="Code envoyé à "+em+". Il est valable 15 minutes.";etape(2);$("co-code").focus();hit("connexion")}
      else m.textContent=j.raison==="limite"?"Trop de demandes. Réessayez dans une heure.":"L'envoi n'a pas marché, réessayez.";
    }).catch(function(){b.disabled=false;b.textContent="Recevoir mon code";m.textContent="Pas de connexion, réessayez."})};
  $("co-retour").onclick=function(){$("co-msg").textContent="";etape(1);$("co-email").focus()};
  $("co-code").oninput=function(){this.value=this.value.replace(/\D/g,"").slice(0,6);if(this.value.length===6)$("code-f").requestSubmit()};
  $("code-f").onsubmit=function(e){e.preventDefault();var c=$("co-code").value,b=this.querySelector("button[type=submit]"),m=$("co-msg");
    if(c.length!==6){m.textContent="Le code fait 6 chiffres.";return}
    b.disabled=true;b.textContent="Vérification...";
    post({action:"verifier",email:emCo,code:c}).then(function(j){b.disabled=false;b.textContent="Me connecter";
      if(j.ok){ls("hop_t",j.t);m.textContent="";$("co-code").value="";hit("connecte");if(window.hopRetour&&hopRetour())return;charger();return}
      m.textContent=j.raison==="code"?"Code incorrect."+(j.reste>0?" Encore "+j.reste+" essai"+(j.reste>1?"s":"")+".":""):j.raison==="essais"?"Trop d'essais. Demandez un nouveau code.":"Ce code a expiré. Demandez-en un nouveau.";
    }).catch(function(){b.disabled=false;b.textContent="Me connecter";m.textContent="Pas de connexion, réessayez."})};
  $("sup-compte").onclick=function(){var b=this;if(b.dataset.ok!=="1"){b.dataset.ok="1";b.textContent="Je confirme : tout supprimer";return}b.disabled=true;post({action:"supprimer_compte",t:ls("hop_t")}).then(function(j){if(!j.ok)throw 0;ls("hop_t",null);ls("hop_pro",null);ls("hop_liens",null);vueConnexion();toast("Compte supprimé. Vos données sont effacées.")}).catch(function(){b.disabled=false;toast("Erreur, réessayez ou écrivez à contact@hoplien.fr")})};
  function iaAfficher(act){var z=$("ia-zone");z.innerHTML='<p class="petit-txt">Chargement...</p>';
    post({action:act,t:ls("hop_t")}).then(function(j){if(!j.ok)throw 0;
      z.innerHTML='<div class="ia-url"><code id="ia-u"></code><button class="ic" id="ia-copier" type="button">Copier</button></div>'+boutonsIA(j.url)+'<ul class="ia-etapes"><li><b>Claude</b> : Paramètres, Connecteurs, ajouter un connecteur personnalisé, puis coller l\'adresse.</li><li><b>ChatGPT</b> : Paramètres, Applications et connecteurs, mode développeur, créer un connecteur avec cette adresse (sans authentification).</li><li><b>Le Chat (Mistral)</b> : Connecteurs, ajouter un connecteur MCP, puis coller l\'adresse.</li><li><b>Gemini</b> : sur gemini.google.com, Paramètres, Applications connectées, ajouter une application personnalisée, puis coller l\'adresse.</li></ul><button class="lien-btn" id="ia-neuf" type="button">Générer une nouvelle adresse</button>';
      $("ia-u").textContent=j.url;
      $("ia-copier").onclick=function(){copier(j.url,this)};
      $("ia-neuf").onclick=function(){var b=this;if(b.dataset.ok!=="1"){b.dataset.ok="1";b.textContent="Confirmer : l'ancienne adresse cessera de marcher";return}iaAfficher("cle_ia_nouvelle");toast("Nouvelle adresse créée")};
    }).catch(function(){z.innerHTML='<p class="petit-txt">Impossible de récupérer l\'adresse, réessayez.</p>'})}
  $("ia-voir").onclick=function(){iaAfficher("cle_ia")};
  $("deco").onclick=function(){ls("hop_t",null);ls("hop_pro",null);vueConnexion();toast("Vous êtes déconnecté")};
  charger();
}

// Compteur de liens : affiché seulement à partir de 1 000 liens (avant, il ferait l'effet inverse)
// Abonnement Pro : gestion depuis le compte (page Gumroad de l'abonnement : carte bancaire, arrêt, reprise)
function aboCompte(j){var e=document.getElementById("moi-abo");if(!e)return;e.classList.remove("cache");
  var fin=j.pro_jusqu&&j.pro_jusqu<"2090"?new Date(j.pro_jusqu).toLocaleDateString("fr-FR"):"";
  if(j.pro&&j.gr_sub){e.innerHTML="Abonnement Pro"+(fin?" payé jusqu'au "+fin:"")+'. <a href="https://app.gumroad.com/subscriptions/'+encodeURIComponent(j.gr_sub)+'/manage" target="_blank" rel="noopener">Gérer mon abonnement</a> (carte bancaire, arrêt)'}
  else if(j.pro&&fin){e.innerHTML="Abonnement Pro payé jusqu'au "+fin+'. Pour le gérer, ouvrez le lien « Gérer l\'abonnement » de votre reçu Gumroad, ou écrivez à <a href="mailto:contact@hoplien.fr">contact@hoplien.fr</a>.'}
  else if(j.pro){e.classList.add("cache")}
  else{e.innerHTML='Compte gratuit. <a href="/pro/">Passer à Hoplien Pro</a> (7 jours gratuits)'}}
// Page Pro : paiement Gumroad en fenêtre par-dessus la page. Le lien porte l'identifiant du compte (hop=gid),
// le ping Gumroad active le Pro tout seul. On surveille le compte jusqu'à ce qu'il passe Pro.
(function(){var b=document.getElementById("pro-payer");if(!b)return;var t=ls("hop_t"),q=document.getElementById("pro-qui");
  if(!t){b.onclick=function(){ls("hop_suite","pro")};return}
  b.textContent="Chargement...";
  post({action:"moi",t:t,liens:[]}).then(function(j){if(!j.ok||!j.gid){ls("hop_t",null);b.textContent="Créer mon compte ou me connecter";b.onclick=function(){ls("hop_suite","pro")};return}
    if(j.pro){b.textContent="Votre compte est déjà Pro";b.href="/compte/";if(q)q.textContent="Compte Pro : "+j.email;return}
    b.href="https://jeremstyke.gumroad.com/l/hoplien-pro?wanted=true&hop="+encodeURIComponent(j.gid);b.className+=" gumroad-button";b.textContent="Démarrer mes 7 jours gratuits";
    if(q)q.textContent="Compte qui passera en Pro : "+j.email+".";
    var g=document.createElement("script");g.src="https://gumroad.com/js/gumroad.js";document.head.appendChild(g);
    b.addEventListener("click",function(){hit("lead","pro_paiement");var n=0,iv=setInterval(function(){if(++n>120){clearInterval(iv);return}
      post({action:"moi",t:t,liens:[]}).then(function(k){if(k.ok&&k.pro){clearInterval(iv);ls("hop_pro","1");location.href="/pro/bienvenue/"}})},5000)});
  }).catch(function(){b.textContent="Pas de connexion, rechargez la page."})})();
// Newsletter : formulaire (pied de page et page dédiée), confirmation et désinscription
document.querySelectorAll(".nl-f").forEach(function(f){f.onsubmit=function(e){e.preventDefault();var i=f.querySelector("input"),b=f.querySelector("button"),m=f.querySelector(".nl-msg"),em=i.value.trim().toLowerCase();
  if(!/^[^\s@]+@[^\s@]+\.[a-z]{2,}$/i.test(em)){m.textContent="Cette adresse n'a pas l'air valide.";return}
  b.disabled=true;post({action:"nl_inscrire",email:em,src:f.dataset.src||"site"}).then(function(j){b.disabled=false;
    m.textContent=j.deja?"Vous êtes déjà inscrit, merci !":j.ok?"Presque fini : cliquez sur le lien reçu par e-mail pour confirmer.":j.raison==="limite"?"Trop d'essais, réessayez dans une heure.":"Oups, réessayez dans un instant.";if(j.ok){i.value="";hit("lead","newsletter")}}).catch(function(){b.disabled=false;m.textContent="Pas de connexion, réessayez."})}});
(function(){if(location.pathname.indexOf("/newsletter")!==0)return;var q=new URLSearchParams(location.search),c=q.get("c"),st=q.get("stop");if(!c&&!st)return;
  var t=document.getElementById("nl-titre"),x=document.getElementById("nl-texte"),f=document.querySelector(".g-tete .nl-f");
  post({action:c?"nl_confirmer":"nl_stop",j:c||st}).then(function(j){if(!j.ok){t.textContent="Lien expiré ou invalide";x.textContent="Inscrivez-vous de nouveau ci-dessous si besoin.";return}
    if(f)f.classList.add("cache");if(c){t.textContent="C'est confirmé, merci !";x.textContent="Vous recevrez les nouveautés Hoplien, 2 e-mails par mois au maximum. Un lien de désinscription est dans chaque e-mail."}
    else{t.textContent="Vous êtes désinscrit";x.textContent="Vous ne recevrez plus nos e-mails. À bientôt sur Hoplien."}})})();
(function(){var c=document.getElementById("compteur");if(!c)return;
fetch("https://txvrlvcxfnylnrpdrxtt.supabase.co/rest/v1/rpc/hop_compteur",{method:"POST",headers:{apikey:KEY,"Content-Type":"application/json"},body:"{}"}).then(function(r){return r.json()}).then(function(n){n=+n;if(n>=1000||ls("aff_moi")==="1"){c.innerHTML="<b>"+n.toLocaleString("fr-FR")+"</b> liens déjà raccourcis";c.classList.remove("cache")}}).catch(function(){})})();

// Page /ia/ : adresse personnelle du connecteur, seulement une fois connecté
function boutonsIA(u){var e=encodeURIComponent,cfg=btoa(JSON.stringify({url:u})),mobile=/Android|iPhone|iPad|iPod|Mobi/i.test(navigator.userAgent);
  return '<div class="ia-boutons"><a class="btn petit" target="_blank" rel="noopener" href="https://claude.ai/customize/connectors?modal=add-custom-connector&connectorName=Hoplien&connectorUrl='+e(u)+'">Ajouter à Claude</a>'
  +(mobile?'':'<a class="btn petit clair" href="https://cursor.com/en/install-mcp?name=hoplien&config='+e(cfg)+'">Ajouter à Cursor</a>'
  +'<a class="btn petit clair" href="vscode:mcp/install?'+e(JSON.stringify({name:"hoplien",type:"http",url:u}))+'">Ajouter à VS Code</a>')+'</div>'
  +(mobile?'<p class="petit-txt">Cursor et VS Code sont des logiciels pour ordinateur : ouvrez cette page sur votre PC pour les ajouter en un clic. ChatGPT, Gemini et Le Chat : copiez l\'adresse et suivez les étapes (sur ordinateur pour ChatGPT et Gemini).</p>':'<p class="petit-txt">ChatGPT, Gemini et Le Chat n\'ont pas encore d\'ajout en un clic : copiez l\'adresse et suivez les étapes.</p>')}
var iap=$("ia-perso");
if(iap&&ls("hop_t")){
  post({action:"cle_ia",t:ls("hop_t")}).then(function(j){if(!j.ok){if(j._s===401||j._s===403)ls("hop_t",null);ls("hop_pro",null);return}
    iap.innerHTML='<p>Ajoutez Hoplien en un clic, ou copiez votre adresse et collez-la dans les réglages de votre IA (étapes plus bas).</p>'+boutonsIA(j.url)+'<div class="ia-url"><code id="ia-u"></code><button class="btn petit" id="ia-c" type="button">Copier</button></div><p class="petit-txt">Besoin d\'une nouvelle adresse ? Rendez-vous dans <a href="../compte/">Mon compte</a>, rubrique Hoplien dans votre IA.</p>';
    $("ia-u").textContent=j.url;$("ia-c").onclick=function(){copier(j.url,this)};
  }).catch(function(){});
}
// Retour vers /ia/ après connexion depuis cette page
window.hopRetour=function(){if(/[?&]retour=ia/.test(location.search)){location.href="../ia/";return true}return false};
// Appli installable (PWA)
// 30 nov 2026 : mise à jour automatique de l'appli installée (nouveau service worker, ou nouvelle version du site au retour dans l'appli)
var HOPV=(function(){var x=document.querySelector('script[src*="hop.js?v="]');return x?x.src.split("v=")[1]:""})(),hopCache=0;
function hopLibre(){var a=document.activeElement;if(a&&/INPUT|TEXTAREA/.test(a.tagName))return false;return !Array.prototype.some.call(document.querySelectorAll("textarea,input[type=url],input[type=text]"),function(i){return i.value&&!i.readOnly})}
if("serviceWorker" in navigator)window.addEventListener("load",function(){navigator.serviceWorker.register("/sw.js",{updateViaCache:"none"}).then(function(reg){
  var deja=!!navigator.serviceWorker.controller,fait=false;
  navigator.serviceWorker.addEventListener("controllerchange",function(){if(deja&&!fait&&hopLibre()){fait=true;location.reload()}});
  document.addEventListener("visibilitychange",function(){if(document.visibilityState==="hidden"){hopCache=Date.now();return}
    if(!hopCache||Date.now()-hopCache<30000)return;
    try{reg.update()}catch(e){}
    fetch("/",{cache:"no-store"}).then(function(r){return r.text()}).then(function(t){var m=t.match(/hop\.js\?v=(\d+)/);if(m&&HOPV&&m[1]!==HOPV&&hopLibre())location.reload()}).catch(function(){})});
}).catch(function(){})});
var invite=null,bi=$("installer");
var bi2=$("installer2");
var appli=window.matchMedia&&matchMedia("(display-mode: standalone)").matches||navigator.standalone;
if(appli&&bi)bi.parentNode.classList.add("cache");
window.addEventListener("beforeinstallprompt",function(e){e.preventDefault();invite=e;if(bi2)bi2.classList.remove("cache")});
function lancer(){if(!invite)return false;invite.prompt();invite.userChoice.then(function(c){if(c.outcome==="accepted"){hit("pwa_installee");if(bi)bi.parentNode.classList.add("cache");if(bi2)bi2.classList.add("cache")}invite=null});return true}
if(bi2)bi2.onclick=lancer;
if(bi)bi.onclick=function(e){if(lancer())e.preventDefault()};
})();
