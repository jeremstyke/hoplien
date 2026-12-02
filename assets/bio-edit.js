// Mon compte : éditeur de la page lien en bio (hoplien.fr/@nom), gratuite avec pub, sans pub en Pro.
(function(){
  var API="https://txvrlvcxfnylnrpdrxtt.supabase.co/functions/v1/hop";
  var Z=document.getElementById("tb-bio"),V=document.getElementById("v-moi");if(!Z||!V)return;
  var GRATUITS={bleu:1,nuit:1,noir:1};var THEMES=[["bleu","Hoplien","#EDF1FF","#2F4BFF"],["nuit","Nuit","#12173A","#8FA2FF"],["sable","Sable","#F3EBDD","#B4572E"],["menthe","Menthe","#DDF3EA","#1E8A5E"],["rose","Rose","#FCE4EC","#D63A7A"],["noir","Noir","#000000","#FFFFFF"]];
  var P=null,S=null,charge=false,PRO=false;
  function tok(){try{return localStorage.getItem("hop_t")}catch(e){return null}}
  function post(o){return fetch(API,{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(o)}).then(function(r){return r.json()})}
  function esc(x){return String(x==null?"":x).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})}
  function $(s){return Z.querySelector(s)}
  function msg(t,ok){var m=$(".bi-msg");if(m){m.textContent=t;m.className="bi-msg"+(ok?" ok":"")}}
  var RAISONS={nom:"Le nom doit faire de 3 à 30 caractères : lettres minuscules, chiffres, point, tiret ou tiret bas.",reserve:"Ce nom est réservé, choisissez-en un autre.",pris:"Ce nom est déjà pris, choisissez-en un autre.",photo:"La photo est trop lourde ou dans un format non accepté.",pro:"La page lien en bio fait partie de l'offre Pro.",jeton:"Votre connexion a expiré, reconnectez-vous."};

  function teaser(){
    Z.innerHTML='<div class="bi-tete"><div><h2>Ma page lien en bio</h2><p>Tous vos liens sur une seule page, à votre nom : <b>hoplien.fr/@vous</b>. À mettre dans votre bio Instagram, TikTok ou LinkedIn. Sans publicité, avec le nombre de visites et de clics.</p></div></div><p><a class="btn" href="/pro/?src=bio">Disponible avec Hoplien Pro</a></p>';
  }
  function lienLigne(l,i){
    return '<li class="bi-l" data-i="'+i+'"><div class="bi-lc"><input class="bi-t" maxlength="60" placeholder="Texte du bouton, ex : Ma boutique" value="'+esc(l.t)+'" aria-label="Texte du bouton"><input class="bi-u" type="url" inputmode="url" placeholder="https://..." value="'+esc(l.u)+'" aria-label="Adresse du lien">'+
      (S&&P&&P.nom&&l.u?'<span class="bi-n">'+(S.clics[i]||0)+' clic'+((S.clics[i]||0)>1?"s":"")+' sur 30 jours</span>':"")+'</div>'+
      '<div class="bi-la"><button type="button" class="bi-h" aria-label="Monter">↑</button><button type="button" class="bi-b" aria-label="Descendre">↓</button><button type="button" class="bi-x" aria-label="Retirer ce lien">✕</button></div></li>';
  }
  function lire(){
    var liens=[];Z.querySelectorAll(".bi-l").forEach(function(li){liens.push({t:li.querySelector(".bi-t").value.trim(),u:li.querySelector(".bi-u").value.trim()})});
    var th=Z.querySelector('input[name="bi-th"]:checked');
    var perso=PRO?{fond:$("#bi-fo").checked?$("#bi-fc").value:null,bouton:$("#bi-bo").checked?$("#bi-bc").value:null,forme:$("#bi-forme").value,police:$("#bi-police").value}:{};
    return{perso:perso,nom:$("#bi-nom").value.trim().toLowerCase().replace(/^@/,""),titre:$("#bi-titre").value.trim(),bio:$("#bi-bio").value.trim(),photo:Z.dataset.photo||null,theme:th?th.value:"bleu",liens:liens};
  }
  function persoHtml(x){
    var dis=PRO?"":" disabled";
    function sel(id,opts,v){return '<select id="'+id+'"'+dis+'>'+opts.map(function(o){return '<option value="'+o[0]+'"'+(v===o[0]?" selected":"")+'>'+o[1]+'</option>'}).join("")+'</select>'}
    return '<fieldset class="bi-pp'+(PRO?"":" lk")+'"><legend>Personnalisation Pro'+(PRO?"":' 🔒')+'</legend>'+
      (PRO?"":'<p class="bi-pn">Vos propres couleurs, la forme des boutons, la police, et pas de publicité ni de mention Hoplien. <a href="/pro/?src=bio-perso">Passer à Pro</a></p>')+
      '<div class="bi-pg"><label>Fond<span class="bi-c"><input type="checkbox" id="bi-fo"'+(x.fond?" checked":"")+dis+'><input type="color" id="bi-fc" value="'+(x.fond||"#edf1ff")+'"'+dis+'></span></label>'+
      '<label>Boutons<span class="bi-c"><input type="checkbox" id="bi-bo"'+(x.bouton?" checked":"")+dis+'><input type="color" id="bi-bc" value="'+(x.bouton||"#ffffff")+'"'+dis+'></span></label>'+
      '<label>Forme des boutons'+sel("bi-forme",[["arrondi","Arrondis"],["carre","Carrés"],["pilule","Pilules"]],x.forme||"arrondi")+'</label>'+
      '<label>Police'+sel("bi-police",[["moderne","Moderne"],["classique","Classique"],["ronde","Ronde"]],x.police||"moderne")+'</label></div></fieldset>';
  }
  function editeur(){
    var p=P||{nom:"",titre:"",bio:"",photo:null,theme:"bleu",liens:[{t:"",u:""}]};
    Z.dataset.photo=p.photo||"";
    var url=P?"hoplien.fr/@"+P.nom:"";
    Z.innerHTML='<div class="bi-tete"><div><h2>Ma page lien en bio</h2><p>Tous vos liens sur une seule page, gratuite. Mettez son adresse dans votre bio Instagram, TikTok ou LinkedIn.'+(PRO?' Sans publicité, et personnalisable, avec votre offre Pro.':' Une publicité s\'affiche en bas de la page. <a href="/pro/?src=bio">Sans publicité avec Hoplien Pro</a>.')+'</p></div>'+
      (P?'<div class="bi-adr"><a href="https://'+url+'" target="_blank" rel="noopener">'+esc(url)+'</a><button class="btn petit" type="button" id="bi-cp">Copier</button></div>':"")+'</div>'+
      (P&&S?'<p class="bi-vues"><b>'+S.vues+'</b> visite'+(S.vues>1?"s":"")+' sur 30 jours</p>':"")+
      '<div class="bi-grille"><div>'+
      '<label for="bi-nom">Adresse de votre page</label><div class="bi-pre"><span>hoplien.fr/@</span><input id="bi-nom" maxlength="30" autocapitalize="off" autocomplete="off" spellcheck="false" placeholder="votrenom" value="'+esc(p.nom)+'"></div>'+
      '<label for="bi-titre">Nom affiché</label><input id="bi-titre" maxlength="60" placeholder="Ex : Atelier Lucie" value="'+esc(p.titre)+'">'+
      '<label for="bi-bio">Petite présentation <small>(facultatif)</small></label><textarea id="bi-bio" maxlength="240" rows="3" placeholder="Ex : Bijoux faits main à Lyon">'+esc(p.bio)+'</textarea>'+
      '<label>Photo ou logo <small>(facultatif)</small></label><div class="bi-ph"><span class="bi-av" id="bi-av"></span><label class="btn clair petit" for="bi-f">Choisir une image</label><input id="bi-f" type="file" accept="image/*" class="cache-v"><button type="button" class="lien-btn" id="bi-phx">Retirer</button></div>'+
      '<fieldset class="bi-th"><legend>Couleurs</legend>'+THEMES.map(function(t){var lk=!PRO&&!GRATUITS[t[0]];return '<label title="'+t[1]+(lk?' (Pro)':'')+'"'+(lk?' class="lk"':'')+'><input type="radio" name="bi-th" value="'+t[0]+'"'+(lk?' disabled':'')+(p.theme===t[0]?" checked":"")+'><span style="background:'+t[2]+';border-color:'+t[3]+'"><i style="background:'+t[3]+'"></i></span>'+t[1]+(lk?' 🔒':'')+'</label>'}).join("")+'</fieldset>'+persoHtml(p.perso||{})+
      '</div><div><h3>Vos liens</h3><ul class="bi-ls">'+p.liens.map(lienLigne).join("")+'</ul><button type="button" class="btn clair petit" id="bi-plus">Ajouter un lien</button></div></div>'+
      '<div class="bi-act"><button type="button" class="btn" id="bi-ok">'+(P?"Enregistrer":"Créer ma page")+'</button>'+(P?'<button type="button" class="lien-btn" id="bi-sup">Supprimer ma page</button>':"")+'</div><p class="bi-msg" role="status"></p>';
    avatar();
    $("#bi-plus").onclick=function(){var ul=$(".bi-ls");if(ul.children.length>=30)return msg("30 liens au maximum.");ul.insertAdjacentHTML("beforeend",lienLigne({t:"",u:""},ul.children.length));ul.lastChild.querySelector(".bi-t").focus()};
    $(".bi-ls").onclick=function(e){var b=e.target.closest("button"),li=e.target.closest(".bi-l");if(!b||!li)return;
      if(b.className==="bi-x"){li.remove()}else if(b.className==="bi-h"&&li.previousElementSibling){li.parentNode.insertBefore(li,li.previousElementSibling)}else if(b.className==="bi-b"&&li.nextElementSibling){li.parentNode.insertBefore(li.nextElementSibling,li)}};
    $("#bi-nom").oninput=function(){var v=this.value.toLowerCase().replace(/^@/,"").replace(/[^a-z0-9._-]/g,"");if(v!==this.value)this.value=v};
    $("#bi-f").onchange=function(){var f=this.files&&this.files[0];if(!f)return;var r=new FileReader();r.onload=function(){var im=new Image();im.onload=function(){var c=document.createElement("canvas"),s=240,w=im.width,h=im.height,m=Math.min(w,h);c.width=c.height=s;var x=c.getContext("2d");x.fillStyle="#fff";x.fillRect(0,0,s,s);x.drawImage(im,(w-m)/2,(h-m)/2,m,m,0,0,s,s);Z.dataset.photo=c.toDataURL("image/jpeg",.85);avatar()};im.onerror=function(){msg("Cette image n'a pas pu être lue.")};im.src=r.result};r.readAsDataURL(f)};
    $("#bi-phx").onclick=function(){Z.dataset.photo="";avatar()};
    if($("#bi-cp"))$("#bi-cp").onclick=function(){var b=this;try{navigator.clipboard.writeText("https://"+url).then(function(){b.textContent="Copié";setTimeout(function(){b.textContent="Copier"},1500)})}catch(e){}};
    if(PRO){$("#bi-fc").oninput=function(){$("#bi-fo").checked=true};$("#bi-bc").oninput=function(){$("#bi-bo").checked=true}}
    $("#bi-ok").onclick=enregistrer;
    if($("#bi-sup"))$("#bi-sup").onclick=function(){var b=this;if(b.dataset.ok!=="1"){b.dataset.ok="1";b.textContent="Je confirme : supprimer ma page";return}
      post({action:"bio_suppr",t:tok()}).then(function(j){if(j.ok){P=null;S=null;editeur();msg("Page supprimée.",true)}})};
  }
  function avatar(){var a=$("#bi-av"),ph=Z.dataset.photo;if(!a)return;a.innerHTML=ph?'<img src="'+ph+'" alt="">':"";$("#bi-phx").style.display=ph?"":"none"}
  function enregistrer(){
    var d=lire(),b=$("#bi-ok");
    if(!d.nom)return msg("Choisissez l'adresse de votre page.");
    d.liens=d.liens.filter(function(l){return l.u});
    if(!d.liens.length)return msg("Ajoutez au moins un lien.");
    b.disabled=true;msg("Enregistrement...");
    post({action:"bio_save",t:tok(),page:d}).then(function(j){b.disabled=false;
      if(!j.ok){return msg(j.raison==="lien"?"Ce lien n'est pas valide : "+(j.lien||""):j.raison==="interdit"?"Ce lien est refusé car il mène vers un site signalé : "+(j.lien||""):RAISONS[j.raison]||"L'enregistrement n'a pas marché, réessayez.")}
      P=j.page;S=j.stats;editeur();msg("C'est en ligne : hoplien.fr/@"+P.nom+". L'aperçu sur les réseaux (WhatsApp, Facebook...) se met à jour dans les 30 minutes.",true);
    }).catch(function(){b.disabled=false;msg("Pas de connexion, réessayez.")});
  }
  function charger(){
    if(charge||!tok())return;charge=true;Z.innerHTML='<p class="bi-msg">Chargement de votre page...</p>';
    post({action:"bio_get",t:tok()}).then(function(j){if(!j.ok){charge=false;Z.innerHTML="";return}P=j.page;S=j.stats;PRO=!!j.pro;editeur()}).catch(function(){charge=false;Z.innerHTML=""});
  }
  function verif(){if(!V.classList.contains("cache"))charger();else{charge=false;Z.innerHTML=""}}
  new MutationObserver(verif).observe(V,{attributes:true,attributeFilter:["class"]});verif();
})();
