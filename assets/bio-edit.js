// Mon compte : interrupteur « Mes liens courts / Ma page bio » et éditeur de la page lien en bio (hoplien.fr/@nom).
// Gratuit : profil, réseaux sociaux, liens, image ou logo du site par lien, emojis, titres de section, 3 thèmes (pub en bas de page).
// Pro : jusqu'à 10 pages, sans pub, fond uni ou dégradé, couleurs libres, style et forme des boutons, 6 polices, photo, lien mis en avant.
(function(){
  var API="https://txvrlvcxfnylnrpdrxtt.supabase.co/functions/v1/hop";
  var Z=document.getElementById("tb-bio"),V=document.getElementById("v-moi");if(!Z||!V)return;
  var GRATUITS={bleu:1,nuit:1,noir:1,blanc:1};
  var THEMES=[["bleu","Hoplien","#EDF1FF","#2F4BFF"],["nuit","Nuit","#12173A","#8FA2FF"],["noir","Noir","#000000","#FFFFFF"],["blanc","Blanc","#FFFFFF","#111111"],["sable","Sable","#F3EBDD","#B4572E"],["menthe","Menthe","#DDF3EA","#1E8A5E"],["rose","Rose","#FCE4EC","#D63A7A"],["lavande","Lavande","#E9E3FF","#7B61FF"],["citron","Citron","#FFF6B8","#2B2A10"],["papier","Papier","#F7F3EA","#2A2620"],["foret","Forêt","#1F3B2D","#C9B458"],["coucher","Coucher de soleil","linear-gradient(170deg,#FF9A62,#D8456B)","#FFE3C2"],["ocean","Océan","linear-gradient(160deg,#0E5E8C,#16B3A8)","#7FE3E0"],["bonbon","Bonbon","linear-gradient(150deg,#FF8FD0,#8A6CFF)","#FFFFFF"],["aurore","Aurore","linear-gradient(135deg,#2BC0A0,#6A5BE2)","#FFFFFF"],["minuit","Minuit","linear-gradient(200deg,#0B1026,#2A1B5C)","#6EE7FF"]];
  var RS=[["instagram","Instagram","Pseudo ou lien"],["tiktok","TikTok","Pseudo ou lien"],["youtube","YouTube","Nom de chaîne ou lien"],["facebook","Facebook","Lien de la page"],["x","X (Twitter)","Pseudo ou lien"],["linkedin","LinkedIn","Lien du profil"],["whatsapp","WhatsApp","Numéro, ex : 0612345678"],["snapchat","Snapchat","Pseudo"],["pinterest","Pinterest","Pseudo ou lien"],["twitch","Twitch","Pseudo"],["spotify","Spotify","Lien Spotify"],["threads","Threads","Pseudo"],["telegram","Telegram","Pseudo ou lien"],["discord","Discord","Lien d'invitation"],["github","GitHub","Pseudo"],["bluesky","Bluesky","Pseudo, ex : nom.bsky.social"],["email","E-mail","vous@exemple.fr"],["site","Site web","https://..."]];
  var BASE={instagram:"https://instagram.com/",tiktok:"https://www.tiktok.com/@",youtube:"https://www.youtube.com/@",facebook:"https://facebook.com/",x:"https://x.com/",linkedin:"https://www.linkedin.com/in/",snapchat:"https://www.snapchat.com/add/",pinterest:"https://pinterest.com/",twitch:"https://twitch.tv/",threads:"https://www.threads.net/@",telegram:"https://t.me/",github:"https://github.com/",bluesky:"https://bsky.app/profile/"};
  var P=null,S=null,charge=false,PRO=false,minuteur=null,PAGES=[],STATS={},MAX=1;
  function tok(){try{return localStorage.getItem("hop_t")}catch(e){return null}}
  function post(o){return fetch(API,{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(o)}).then(function(r){return r.json()})}
  function esc(x){return String(x==null?"":x).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})}
  function $(s){return Z.querySelector(s)}
  function msg(t,ok){var m=$(".bi-msg");if(m){m.textContent=t;m.className="bi-msg"+(ok?" ok":"")}}
  var RAISONS={nom:"L'adresse doit faire de 3 à 30 caractères : lettres minuscules, chiffres, point, tiret ou tiret bas.",reserve:"Cette adresse est réservée, choisissez-en une autre.",pris:"Cette adresse est déjà prise, choisissez-en une autre.",photo:"La photo est trop lourde ou dans un format non accepté.",jeton:"Votre connexion a expiré, reconnectez-vous.",pro_multi:"Plusieurs pages, c'est avec Hoplien Pro.",max:"10 pages au maximum."};

  // Interrupteur entre le tableau des liens courts et la page bio
  var sw=document.createElement("div");sw.className="bi-switch";sw.setAttribute("role","tablist");
  sw.innerHTML='<button type="button" role="tab" data-v="liens">Mes liens courts</button><button type="button" role="tab" data-v="bio">Ma page bio</button>';
  V.insertBefore(sw,V.firstChild);
  function vue(v){try{localStorage.setItem("hop_vue",v)}catch(e){}V.classList.toggle("vue-bio",v==="bio");sw.querySelectorAll("button").forEach(function(b){var on=b.dataset.v===v;b.classList.toggle("on",on);b.setAttribute("aria-selected",on)});if(v==="bio")charger()}
  sw.onclick=function(e){var b=e.target.closest("button");if(b)vue(b.dataset.v)};

  function versUrl(k,v){v=String(v||"").trim();if(!v)return"";
    if(k==="email")return v.replace(/^mailto:/i,"");
    if(k==="whatsapp"&&!/^https?:/i.test(v)){var d=v.replace(/\D/g,"");if(/^0\d{9}$/.test(d))d="33"+d.slice(1);return d?"https://wa.me/"+d:""}
    if(/^https?:\/\//i.test(v)||/^[\w-]+(\.[\w-]+)+\//.test(v))return v;
    if(BASE[k])return BASE[k]+v.replace(/^@/,"");
    return v}
  function versSaisie(r){return r.k==="email"?r.u.replace(/^mailto:/i,""):r.u}

  function ligneLien(l,i){
    if(l.s)return '<li class="bi-l bi-sec"><div class="bi-lc"><input class="bi-t" maxlength="60" placeholder="Titre de section, ex : Ma boutique" value="'+esc(l.t)+'" aria-label="Titre de section"><span class="bi-n">Titre de section</span></div>'+boutons()+'</li>';
    var n=S&&S.clics?S.clics[i]||0:null;
    return '<li class="bi-l" data-img="'+esc(l.i||"")+'"><div class="bi-lc"><div class="bi-l1"><input class="bi-e" maxlength="4" placeholder="🙂" value="'+esc(l.e||"")+'" aria-label="Emoji (facultatif)"><input class="bi-t" maxlength="60" placeholder="Texte du bouton, ex : Ma boutique" value="'+esc(l.t)+'" aria-label="Texte du bouton"></div>'+
      '<input class="bi-u" type="url" inputmode="url" placeholder="https://..." value="'+esc(l.u||"")+'" aria-label="Adresse du lien">'+
      '<div class="bi-img"><span class="bi-ith"></span><label class="bi-ib">Image<input type="file" accept="image/*" class="cache-v bi-if"></label><button type="button" class="bi-ia">Logo du site</button><button type="button" class="bi-ix">Sans image</button></div>'+
      '<div class="bi-opts"><label class="bi-mav'+(PRO?"":" lk")+'"><input type="radio" name="bi-avant" class="bi-ra"'+(PRO?"":" disabled")+'> Mettre en avant'+(PRO?"":" 🔒")+'</label>'+
      '<label class="bi-mav"><input type="checkbox" class="bi-hid"'+(l.h?" checked":"")+'> Masquer</label>'+
      '<label class="bi-mav'+(PRO?"":" lk")+'" title="Pour un lien YouTube ou Spotify"><input type="checkbox" class="bi-vid"'+(l.v?" checked":"")+(PRO?"":" disabled")+'> Lecteur vidéo ou musique dans la page'+(PRO?"":" 🔒")+'</label></div>'+
      '<div class="bi-dates'+(PRO?"":" lk")+'"><span>Visible'+(PRO?"":" 🔒")+'</span><label>du <input type="date" class="bi-d1" value="'+esc(l.d1||"")+'"'+(PRO?"":" disabled")+'></label><label>au <input type="date" class="bi-d2" value="'+esc(l.d2||"")+'"'+(PRO?"":" disabled")+'></label></div>'+
      (n!==null&&P&&l.u?'<span class="bi-n">'+n+' clic'+(n>1?"s":"")+' sur 30 jours</span>':"")+'</div>'+boutons()+'</li>';
  }
  function boutons(){return '<div class="bi-la"><button type="button" class="bi-h" aria-label="Monter">↑</button><button type="button" class="bi-b" aria-label="Descendre">↓</button><button type="button" class="bi-x" aria-label="Retirer">✕</button></div>'}
  function ligneRs(r){
    var o=RS.map(function(x){return '<option value="'+x[0]+'"'+(r.k===x[0]?" selected":"")+'>'+x[1]+'</option>'}).join("");
    var ph=(RS.filter(function(x){return x[0]===r.k})[0]||RS[0])[2];
    return '<li class="bi-r"><select class="bi-rk" aria-label="Réseau">'+o+'</select><input class="bi-ru" placeholder="'+esc(ph)+'" value="'+esc(r.u?versSaisie(r):"")+'" aria-label="Pseudo ou lien"><button type="button" class="bi-x" aria-label="Retirer">✕</button></li>';
  }
  function sel(id,opts,v){return '<select id="'+id+'"'+(PRO?"":" disabled")+'>'+opts.map(function(o){return '<option value="'+o[0]+'"'+(v===o[0]?" selected":"")+'>'+o[1]+'</option>'}).join("")+'</select>'}
  function coul(id,v,def){return '<input type="color" id="'+id+'" value="'+(v||def)+'"'+(PRO?"":" disabled")+'>'}
  // Liste où seules certaines options sont Pro (marquées d'un cadenas pour les comptes gratuits)
  function selP(id,opts,v){return '<select id="'+id+'">'+opts.map(function(o){var lk=o[2]&&!PRO;return '<option value="'+o[0]+'"'+(v===o[0]?" selected":"")+(lk?" disabled":"")+'>'+o[1]+(lk?" (Pro)":"")+'</option>'}).join("")+'</select>'}
  function cadenas(){return PRO?"":' <span class="bi-pro">Pro</span>'}

  function prendre(j){PAGES=j.pages||[];STATS=j.stats||{};MAX=j.max||1;PRO=!!j.pro;P=j.page||null;S=j.stat||null}
  function barre(){
    if(!PAGES.length)return"";
    var h='<div class="bi-pages" role="tablist" aria-label="Mes pages">'+PAGES.map(function(x){return '<button type="button" class="bi-pg'+(P&&P.nom===x.nom?" on":"")+'" data-nom="'+esc(x.nom)+'">@'+esc(x.nom)+'</button>'}).join("");
    h+=PRO?(PAGES.length<MAX?'<button type="button" class="bi-pg bi-new'+(P?"":" on")+'">+ Nouvelle page</button>':""):'<a class="bi-pg bi-new lk" href="/pro/?src=bio-pages">+ Autre page <span class="bi-pro">Pro</span></a>';
    return h+'</div>';
  }
  function editeur(){
    var p=P||{nom:"",titre:"",bio:"",photo:null,theme:"bleu",liens:[{t:"",u:""}],reseaux:[],perso:{}};
    var x=p.perso||{};Z.dataset.photo=p.photo||"";Z.dataset.fimg=x.fond_img||"";
    var url=P?"hoplien.fr/@"+P.nom:"";
    Z.innerHTML=barre()+'<div class="bi-tete"><div><h2>'+(P?'Ma page lien en bio':PAGES.length?'Nouvelle page':'Ma page lien en bio')+'</h2><p>Tous vos liens sur une seule page, à mettre dans votre bio Instagram, TikTok ou LinkedIn. '+(PRO?"Sans mention Hoplien, avec toute la personnalisation Pro.":'Gratuite, avec un bouton « Créez votre page » de Hoplien en bas. <a href="/pro/?src=bio">Sans ce bouton, plusieurs pages et bien plus personnalisable avec Hoplien Pro, 0,99 € pour 1 an jusqu\'au 31 décembre</a>.')+'</p></div>'+
      (P?'<div class="bi-adr"><a href="https://'+url+'" target="_blank" rel="noopener">'+esc(url)+'</a><button class="btn petit" type="button" id="bi-cp">Copier</button></div>':"")+'</div>'+
      (P&&S?'<p class="bi-vues"><b>'+S.vues+'</b> visite'+(S.vues>1?"s":"")+' sur 30 jours</p>':"")+
      '<div class="bi-cols"><div class="bi-form">'+
      '<details class="bi-bloc" open><summary>Profil</summary>'+
        '<label for="bi-nom">Adresse de votre page</label><div class="bi-pre"><span>hoplien.fr/@</span><input id="bi-nom" maxlength="30" autocapitalize="off" autocomplete="off" spellcheck="false" placeholder="votrenom" value="'+esc(p.nom)+'"></div>'+
        '<label for="bi-titre">Nom affiché</label><input id="bi-titre" maxlength="60" placeholder="Ex : Atelier Lucie" value="'+esc(p.titre)+'">'+
        '<label for="bi-bio">Petite présentation <small>(facultatif)</small></label><textarea id="bi-bio" maxlength="240" rows="3" placeholder="Ex : Bijoux faits main à Lyon">'+esc(p.bio)+'</textarea>'+
        '<label>Photo ou logo <small>(facultatif)</small></label><div class="bi-ph"><span class="bi-avt" id="bi-avt"></span><label class="btn clair petit" for="bi-f">Choisir une image</label><input id="bi-f" type="file" accept="image/*" class="cache-v"><button type="button" class="lien-btn" id="bi-phx">Retirer</button></div>'+
        '<div class="bi-g2"><label>Forme de la photo'+cadenas()+sel("bi-pf",[["rond","Ronde"],["carre","Carrée"]],x.photo_forme||"rond")+'</label><label>Taille de la photo'+cadenas()+sel("bi-pt",[["petite","Petite"],["moyenne","Moyenne"],["grande","Grande"]],x.photo_taille||"moyenne")+'</label></div>'+
      '</details>'+
      '<details class="bi-bloc" open><summary>Réseaux sociaux</summary><p class="bi-aide">Des icônes cliquables sous votre nom.</p><ul class="bi-rs">'+(p.reseaux||[]).map(ligneRs).join("")+'</ul><button type="button" class="btn clair petit" id="bi-rplus">Ajouter un réseau</button>'+
        '<label>Position des icônes'+cadenas()+sel("bi-rp",[["haut","Sous le nom"],["bas","En bas de la page"]],x.reseaux_pos||"haut")+'</label></details>'+
      '<details class="bi-bloc" open><summary>Liens</summary><ul class="bi-ls">'+p.liens.map(ligneLien).join("")+'</ul><div class="bi-act2"><button type="button" class="btn clair petit" id="bi-plus">Ajouter un lien</button><button type="button" class="btn clair petit" id="bi-splus">Ajouter un titre de section</button></div>'+
        '<label>Effet sur le lien mis en avant'+cadenas()+sel("bi-anim",[["pulse","Il pulse doucement"],["battement","Battement de cœur"],["brille","Un reflet passe dessus"],["arcenciel","Contour arc-en-ciel"],["secoue","Il se secoue"],["vibre","Il vibre"],["rebond","Il rebondit"],["zoom","Il grossit et rétrécit"],["clignote","Il clignote"],["aucune","Aucun effet"]],x.animation||"pulse")+'</label></details>'+
      '<details class="bi-bloc" open><summary>Apparence</summary>'+
        '<fieldset class="bi-th"><legend>Thème</legend>'+THEMES.map(function(t){var lk=!PRO&&!GRATUITS[t[0]];return '<label title="'+t[1]+'"'+(lk?' class="lk"':'')+'><input type="radio" name="bi-th" value="'+t[0]+'"'+(lk?' disabled':'')+(p.theme===t[0]?" checked":"")+'><span style="background:'+t[2]+';border-color:'+t[3]+'"><i style="background:'+t[3]+'"></i></span>'+t[1]+(lk?' 🔒':'')+'</label>'}).join("")+'</fieldset>'+
        '<div class="bi-pp'+(PRO?"":" lk")+'"><p class="bi-ppt">Personnalisation Pro'+(PRO?"":' 🔒')+'</p>'+(PRO?'<p class="bi-aide">Vos réglages remplacent les couleurs du thème.</p>':'<p class="bi-aide">Fond en dégradé, vos propres couleurs, 5 styles de boutons, 6 polices, jusqu\'à 10 pages et pas de bouton Hoplien en bas. <a href="/pro/?src=bio-perso">Passer à Pro pour 0,99 € (1 an, offre jusqu\'au 31 décembre)</a></p>')+
        '<div class="bi-g2">'+
        '<label>Mise en page'+sel("bi-lay",[["classique","Classique, photo au centre"],["banniere","Bannière en haut"],["gauche","Photo à gauche du nom"]],x.layout||"classique")+'</label>'+
        '<label>Disposition des liens'+sel("bi-ll",[["liste","Liste"],["grille","Grille de 2 colonnes"]],x.liens_layout||"liste")+'</label>'+
        '<label>Fond'+sel("bi-ft",[["theme","Celui du thème"],["uni","Couleur unie"],["degrade","Dégradé"],["motif","Motif"],["image","Image"]],x.fond_type&&(x.fond||x.fond_type==="image")?x.fond_type:"theme")+'</label>'+
        '<label>Couleurs du fond<span class="bi-c">'+coul("bi-f1",x.fond,"#2f4bff")+coul("bi-f2",x.fond2,"#8fa2ff")+'</span></label>'+
        '<label>Sens du dégradé'+sel("bi-ang",[["180","Vers le bas"],["135","En diagonale"],["90","Vers la droite"],["45","Diagonale montante"],["0","Vers le haut"]],String(x.angle==null?180:x.angle))+'</label>'+
        '<label>Motif'+sel("bi-motif",[["points","Points"],["grille","Grille"],["diagonales","Rayures"],["vagues","Vagues"],["confettis","Confettis"]],x.motif||"points")+'</label>'+
        '<label>Image de fond<span class="bi-c"><span class="bi-fim" id="bi-fim"></span><label class="bi-ib">Choisir<input type="file" accept="image/*" id="bi-fif" class="cache-v"'+(PRO?"":" disabled")+'></label></span></label>'+
        '<label>Assombrir l\'image <output id="bi-vo">'+(x.voile==null?35:x.voile)+' %</output><input type="range" id="bi-voile" min="0" max="80" step="5" value="'+(x.voile==null?35:x.voile)+'"'+(PRO?"":" disabled")+'></label>'+
        '<label>Couleur du texte'+sel("bi-tx",[["auto","Automatique"],["perso","Choisie"]],x.texte?"perso":"auto")+'<span class="bi-c">'+coul("bi-txc",x.texte,"#12173a")+'</span></label>'+
        '<label>Taille du texte'+sel("bi-ts",[["petit","Petite"],["normal","Normale"],["grand","Grande"]],x.taille_texte||"normal")+'</label>'+
        '<label>Style des boutons'+sel("bi-st",[["ombre","Ombre décalée"],["plein","Plein"],["contour","Contour"],["doux","Ombre douce"],["verre","Verre dépoli"],["neon","Néon"],["minimal","Souligné"]],x.style||"ombre")+'</label>'+
        '<label>Forme des boutons'+sel("bi-forme",[["arrondi","Arrondis"],["carre","Carrés"],["pilule","Pilules"]],x.forme||"arrondi")+'</label>'+
        '<label>Couleur des boutons'+sel("bi-bo",[["theme","Celle du thème"],["perso","Choisie"]],x.bouton?"perso":"theme")+'<span class="bi-c">'+coul("bi-bc",x.bouton,"#ffffff")+coul("bi-btc",x.bouton_texte,"#12173a")+'</span><small>Fond, puis texte</small></label>'+
        '<label>Couleur de l\'ombre et du contour<span class="bi-c">'+coul("bi-om",x.ombre,"#12173a")+'</span></label>'+
        '<label>Police'+sel("bi-police",[["moderne","Moderne"],["geometrique","Géométrique"],["douce","Douce"],["ronde","Ronde"],["classique","Classique"],["elegante","Élégante"],["magazine","Magazine"],["machine","Machine à écrire"],["manuscrite","Manuscrite"],["affiche","Affiche"],["impact","Impact"],["retro","Rétro"]],x.police||"moderne")+'</label>'+
        '</div></div>'+
        '<div class="bi-pp'+(PRO?"":" lk")+'"><p class="bi-ppt">Référencement et partage'+(PRO?"":' 🔒')+'</p><p class="bi-aide">Le titre et la description affichés par Google et dans les aperçus.</p>'+
        '<label>Titre de la page<input id="bi-seot" maxlength="70" placeholder="Ex : Atelier Lucie, bijoux faits main" value="'+esc(x.seo_titre||"")+'"'+(PRO?"":" disabled")+'></label>'+
        '<label>Description<textarea id="bi-seod" maxlength="170" rows="2"'+(PRO?"":" disabled")+'>'+esc(x.seo_desc||"")+'</textarea></label></div>'+
      '</details>'+
      '<details class="bi-bloc" open><summary>Animations</summary><p class="bi-aide">Pour donner vie à votre page. Les options marquées Pro sont réservées à Hoplien Pro.</p><div class="bi-g2">'+
        '<label>À l\'ouverture de la page'+selP("bi-en",[["aucune","Aucune"],["apparition","Fondu"],["glissement","Les liens glissent vers le haut"],["cascade","Les liens arrivent de côté",1],["zoom","Zoom",1],["rebond","Rebond",1]],x.entree||"aucune")+'</label>'+
        '<label>Au survol des liens'+selP("bi-sv",[["aucun","Aucun"],["souleve","Le lien se soulève"],["grossit","Le lien grossit",1],["penche","Le lien penche",1],["brille","Un reflet passe",1]],x.survol||"aucun")+'</label>'+
        '<label>Animation du fond'+selP("bi-fa",[["aucune","Aucune"],["neige","Neige qui tombe"],["confettis","Confettis",1],["bulles","Bulles",1],["etoiles","Étoiles qui scintillent",1],["coeurs","Cœurs qui montent",1],["degrade","Dégradé qui bouge",1]],x.fond_anim||"aucune")+'</label>'+
        '<label>Animation de la photo'+selP("bi-pa",[["aucune","Aucune"],["halo","Halo lumineux",1],["flotte","Elle flotte",1],["tourne","Elle tourne lentement",1]],x.photo_anim||"aucune")+'</label>'+
        '</div></details>'+
      '<div class="bi-act"><button type="button" class="btn" id="bi-ok">'+(P?"Enregistrer":"Créer ma page")+'</button>'+(P?'<button type="button" class="lien-btn" id="bi-sup">Supprimer ma page</button>':"")+'</div><p class="bi-msg" role="status"></p>'+
      '</div><div class="bi-apercu"><p class="bi-at">Aperçu</p><div class="bi-tel"><iframe id="bi-ifr" title="Aperçu de votre page"></iframe></div></div></div>';
    if(PRO&&typeof x.en_avant==="number")Z.querySelectorAll(".bi-l").forEach(function(li,i){if(i===x.en_avant){var r=li.querySelector(".bi-ra");if(r)r.checked=true}});
    if(x.ombre)$("#bi-om").dataset.on="1";fondImg();avatar();vignettes();brancher();apercu();
  }
  function fondImg(){var t=$("#bi-fim");if(t)t.innerHTML=Z.dataset.fimg?'<img src="'+Z.dataset.fimg+'" alt="">':""}
  function vignettes(){Z.querySelectorAll(".bi-l:not(.bi-sec)").forEach(function(li){var t=li.querySelector(".bi-ith"),v=li.dataset.img,u=li.querySelector(".bi-u").value;if(!t)return;var src=v==="auto"?(function(){try{return"https://www.google.com/s2/favicons?sz=64&domain="+new URL(/^https?:/i.test(u)?u:"https://"+u).hostname}catch(e){return""}})():v;t.innerHTML=src?'<img src="'+src+'" alt="">':"";li.querySelector(".bi-ix").style.display=v?"":"none"})}
  var branche=false;
  function brancher(){
    $("#bi-plus").onclick=function(){var ul=$(".bi-ls");if(ul.children.length>=30)return msg("30 lignes au maximum.");ul.insertAdjacentHTML("beforeend",ligneLien({t:"",u:""},-1));ul.lastChild.querySelector(".bi-t").focus();apercu()};
    $("#bi-splus").onclick=function(){var ul=$(".bi-ls");if(ul.children.length>=30)return msg("30 lignes au maximum.");ul.insertAdjacentHTML("beforeend",ligneLien({s:1,t:""},-1));ul.lastChild.querySelector(".bi-t").focus();apercu()};
    $("#bi-rplus").onclick=function(){var ul=$(".bi-rs");if(ul.children.length>=18)return;var pris={};ul.querySelectorAll(".bi-rk").forEach(function(s){pris[s.value]=1});var k=(RS.filter(function(r){return!pris[r[0]]})[0]||RS[0])[0];ul.insertAdjacentHTML("beforeend",ligneRs({k:k,u:""}));ul.lastChild.querySelector(".bi-ru").focus()};
    $("#bi-nom").oninput=function(){var v=this.value.toLowerCase().replace(/^@/,"").replace(/[^a-z0-9._-]/g,"");if(v!==this.value)this.value=v};
    $("#bi-f").onchange=function(){var f=this.files&&this.files[0];if(!f)return;var r=new FileReader();r.onload=function(){var im=new Image();im.onload=function(){var c=document.createElement("canvas"),s=320,w=im.width,h=im.height,m=Math.min(w,h);c.width=c.height=s;var g=c.getContext("2d");g.fillStyle="#fff";g.fillRect(0,0,s,s);g.drawImage(im,(w-m)/2,(h-m)/2,m,m,0,0,s,s);Z.dataset.photo=c.toDataURL("image/jpeg",.85);avatar();apercu()};im.onerror=function(){msg("Cette image n'a pas pu être lue.")};im.src=r.result};r.readAsDataURL(f)};
    $("#bi-phx").onclick=function(){Z.dataset.photo="";avatar();apercu()};
    if($("#bi-cp"))$("#bi-cp").onclick=function(){var b=this;try{navigator.clipboard.writeText("https://hoplien.fr/@"+P.nom).then(function(){b.textContent="Copié";setTimeout(function(){b.textContent="Copier"},1500)})}catch(e){}};
    $("#bi-ok").onclick=enregistrer;
    if($("#bi-sup"))$("#bi-sup").onclick=function(){var b=this;if(b.dataset.ok!=="1"){b.dataset.ok="1";b.textContent="Je confirme : supprimer ma page";return}
      post({action:"bio_suppr",t:tok(),nom:P.nom}).then(function(j){if(j.ok){prendre(j);editeur();msg("Page supprimée.",true)}})};
    if(branche)return;branche=true;
    Z.addEventListener("click",function(e){var b=e.target.closest("button.bi-pg");if(!b)return;if(b.classList.contains("bi-new")){P=null;S=null}else{P=PAGES.filter(function(x){return x.nom===b.dataset.nom})[0]||null;S=P?STATS[P.nom]||{vues:0,clics:{}}:null}editeur()});
    Z.addEventListener("click",function(e){var b=e.target.closest("button");if(!b)return;var li=b.closest(".bi-l,.bi-r");if(!li)return;
      if(b.classList.contains("bi-ia")||b.classList.contains("bi-ix")){li.dataset.img=b.classList.contains("bi-ia")?"auto":"";vignettes();apercu();return}
      if(b.classList.contains("bi-x"))li.remove();else if(b.classList.contains("bi-h")&&li.previousElementSibling)li.parentNode.insertBefore(li,li.previousElementSibling);else if(b.classList.contains("bi-b")&&li.nextElementSibling)li.parentNode.insertBefore(li.nextElementSibling,li);else return;apercu()});
    Z.addEventListener("input",function(e){var id=e.target.id;
      if((id==="bi-f1"||id==="bi-f2")&&$("#bi-ft").value==="theme")$("#bi-ft").value=id==="bi-f2"?"degrade":"uni";
      if(id==="bi-txc")$("#bi-tx").value="perso";if(id==="bi-om")e.target.dataset.on="1";if(id==="bi-voile")$("#bi-vo").textContent=e.target.value+" %";if(id==="bi-bc"||id==="bi-btc")$("#bi-bo").value="perso";
      clearTimeout(minuteur);minuteur=setTimeout(apercu,250)});
    Z.addEventListener("change",function(e){if(e.target.id==="bi-fif"){var ff=e.target.files&&e.target.files[0];if(ff){var rr=new FileReader();rr.onload=function(){var im=new Image();im.onload=function(){var c=document.createElement("canvas"),W=720,H=Math.round(W*im.height/im.width);if(H>1280)H=1280;c.width=W;c.height=H;c.getContext("2d").drawImage(im,0,0,W,H);var q=.8,d=c.toDataURL("image/jpeg",q);while(d.length>250000&&q>.35){q-=.1;d=c.toDataURL("image/jpeg",q)}Z.dataset.fimg=d;$("#bi-ft").value="image";fondImg();apercu()};im.src=rr.result};rr.readAsDataURL(ff)}return}
      if(e.target.classList.contains("bi-if")){var li=e.target.closest(".bi-l"),f=e.target.files&&e.target.files[0];if(f){var r=new FileReader();r.onload=function(){var im=new Image();im.onload=function(){var c=document.createElement("canvas"),s=96,w=im.width,h=im.height,m=Math.min(w,h);c.width=c.height=s;var g=c.getContext("2d");g.fillStyle="#fff";g.fillRect(0,0,s,s);g.drawImage(im,(w-m)/2,(h-m)/2,m,m,0,0,s,s);li.dataset.img=c.toDataURL("image/jpeg",.82);vignettes();apercu()};im.src=r.result};r.readAsDataURL(f)}return}if(e.target.classList.contains("bi-rk")){var ph=(RS.filter(function(x){return x[0]===e.target.value})[0]||RS[0])[2];e.target.nextElementSibling.placeholder=ph}apercu()});
  }
  function avatar(){var a=$("#bi-avt"),ph=Z.dataset.photo;if(!a)return;a.innerHTML=ph?'<img src="'+ph+'" alt="">':"";$("#bi-phx").style.display=ph?"":"none"}
  function lire(){
    var liens=[],avant=-1;
    Z.querySelectorAll(".bi-l").forEach(function(li,i){
      if(li.classList.contains("bi-sec"))liens.push({s:1,t:li.querySelector(".bi-t").value.trim()});
      else{liens.push({e:li.querySelector(".bi-e").value.trim(),t:li.querySelector(".bi-t").value.trim(),u:li.querySelector(".bi-u").value.trim(),i:li.dataset.img||undefined,h:li.querySelector(".bi-hid").checked?1:undefined,v:li.querySelector(".bi-vid").checked?1:undefined,d1:li.querySelector(".bi-d1").value||undefined,d2:li.querySelector(".bi-d2").value||undefined});if(li.querySelector(".bi-ra").checked)avant=i}});
    var reseaux=[];Z.querySelectorAll(".bi-r").forEach(function(li){var k=li.querySelector(".bi-rk").value,u=versUrl(k,li.querySelector(".bi-ru").value);if(u)reseaux.push({k:k,u:k==="email"?"mailto:"+u:u})});
    var th=Z.querySelector('input[name="bi-th"]:checked'),perso={entree:$("#bi-en").value,survol:$("#bi-sv").value,fond_anim:$("#bi-fa").value,photo_anim:$("#bi-pa").value};
    if(PRO){
      var ft=$("#bi-ft").value;
      if(ft==="uni"||ft==="degrade"||ft==="motif"){perso.fond_type=ft;perso.fond=$("#bi-f1").value;if(ft==="degrade"){perso.fond2=$("#bi-f2").value;perso.angle=+$("#bi-ang").value}if(ft==="motif")perso.motif=$("#bi-motif").value}
      if(ft==="image"&&Z.dataset.fimg){perso.fond_type="image";perso.fond_img=Z.dataset.fimg;perso.voile=+$("#bi-voile").value}
      if($("#bi-tx").value==="perso")perso.texte=$("#bi-txc").value;
      if($("#bi-bo").value==="perso"){perso.bouton=$("#bi-bc").value;perso.bouton_texte=$("#bi-btc").value}
      if($("#bi-om").dataset.on)perso.ombre=$("#bi-om").value;
      perso.style=$("#bi-st").value;perso.forme=$("#bi-forme").value;perso.police=$("#bi-police").value;perso.photo_forme=$("#bi-pf").value;perso.photo_taille=$("#bi-pt").value;perso.reseaux_pos=$("#bi-rp").value;perso.animation=$("#bi-anim").value;
      perso.layout=$("#bi-lay").value;perso.liens_layout=$("#bi-ll").value;perso.taille_texte=$("#bi-ts").value;
      if($("#bi-seot").value.trim())perso.seo_titre=$("#bi-seot").value.trim();if($("#bi-seod").value.trim())perso.seo_desc=$("#bi-seod").value.trim();
      if(avant>=0)perso.en_avant=avant;
    }
    return{nom:$("#bi-nom").value.trim().toLowerCase().replace(/^@/,""),titre:$("#bi-titre").value.trim(),bio:$("#bi-bio").value.trim(),photo:Z.dataset.photo||null,theme:th?th.value:"bleu",liens:liens,reseaux:reseaux,perso:perso};
  }
  // Aperçu en direct : la vraie page, rendue par assets/bio.js dans un cadre
  function apercu(){
    var f=$("#bi-ifr");if(!f)return;var d=lire();
    var j={etat:"ok",pro:PRO,nom:d.nom||"votrenom",titre:d.titre||"Votre nom",bio:d.bio,photo:d.photo,theme:d.theme,perso:d.perso,
      liens:d.liens.filter(function(l){return l.s?l.t:l.t||l.u}).map(function(l){return l.s?l:{e:l.e,i:l.i,h:l.h,v:l.v,d1:l.d1,d2:l.d2,t:l.t||l.u,u:/^https?:/i.test(l.u)?l.u:"https://"+(l.u||"exemple.fr")}}),
      reseaux:d.reseaux.map(function(r){return{k:r.k,u:/^(https?:|mailto:)/i.test(r.u)?r.u:"https://"+r.u}})};
    var doc='<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><link href="https://fonts.googleapis.com/css2?family=Familjen+Grotesk:wght@500;700&family=Atkinson+Hyperlegible:wght@400;700&display=swap" rel="stylesheet"><style>a{pointer-events:none}</style><script>window.HOP_BIO_APERCU=1<\/script><script src="/assets/bio.js?v=10"><\/script></head><body><script>HOP_BIO_RENDU('+JSON.stringify(j).replace(/</g,"\\u003c")+')<\/script></body></html>';
    f.srcdoc=doc;
  }
  function enregistrer(){
    var d=lire(),b=$("#bi-ok");
    if(!d.nom)return msg("Choisissez l'adresse de votre page.");
    if(!d.liens.some(function(l){return l.u})&&!d.reseaux.length)return msg("Ajoutez au moins un lien ou un réseau.");
    d.ancien=P?P.nom:"";b.disabled=true;msg("Enregistrement...");
    post({action:"bio_save",t:tok(),page:d}).then(function(j){b.disabled=false;
      if(!j.ok)return msg(j.raison==="lien"?"Ce lien n'est pas valide : "+(j.lien||""):j.raison==="interdit"?"Ce lien est refusé car il mène vers un site signalé : "+(j.lien||""):RAISONS[j.raison]||"L'enregistrement n'a pas marché, réessayez.");
      prendre(j);editeur();msg("C'est en ligne : hoplien.fr/@"+P.nom+". L'aperçu sur les réseaux (WhatsApp, Facebook...) se met à jour dans les 30 minutes.",true);
    }).catch(function(){b.disabled=false;msg("Pas de connexion, réessayez.")});
  }
  function charger(){
    if(charge||!tok())return;charge=true;Z.innerHTML='<p class="bi-msg">Chargement de votre page...</p>';
    post({action:"bio_get",t:tok()}).then(function(j){if(!j.ok){charge=false;Z.innerHTML="";return}prendre(j);editeur()}).catch(function(){charge=false;Z.innerHTML=""});
  }
  function verif(){if(V.classList.contains("cache")){charge=false;Z.innerHTML="";return}
    var v="liens";try{v=location.hash==="#bio"?"bio":localStorage.getItem("hop_vue")||"liens"}catch(e){}vue(v)}
  new MutationObserver(function(ms){ms.forEach(function(m){var avant=(m.oldValue||"").split(" ").indexOf("cache")>-1;if(avant!==V.classList.contains("cache"))verif()})}).observe(V,{attributes:true,attributeFilter:["class"],attributeOldValue:true});verif();
})();
