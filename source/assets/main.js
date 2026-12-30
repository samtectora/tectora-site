/* Tectora Projects — site behaviour */
(function(){
  // Mobile nav
  var t=document.querySelector('.nav-toggle'),n=document.querySelector('nav.main');
  if(t&&n){t.addEventListener('click',function(){var o=n.classList.toggle('open');t.setAttribute('aria-expanded',o);t.textContent=o?'✕':'☰';});}

  // Back to top
  var top=document.querySelector('.to-top');
  if(top){window.addEventListener('scroll',function(){top.classList.toggle('show',window.scrollY>700)});top.addEventListener('click',function(){window.scrollTo({top:0,behavior:'smooth'})});}

  // Year
  document.querySelectorAll('[data-year]').forEach(function(e){e.textContent=new Date().getFullYear()});

  // Quote form: pre-select service from ?service=
  var sel=document.getElementById('service');
  if(sel){
    var p=new URLSearchParams(window.TECTORA_QUERY||location.search).get('service');
    if(p){
      var found=false;
      for(var i=0;i<sel.options.length;i++){if(sel.options[i].value===p){sel.selectedIndex=i;found=true;break;}}
      if(!found){var o=document.createElement('option');o.value=p;o.textContent=p;o.selected=true;sel.appendChild(o);}
    }
    var area=new URLSearchParams(window.TECTORA_QUERY||location.search).get('area');
    var pcf=document.getElementById('postcode-field');
    if(area&&pcf){pcf.placeholder='e.g. '+area;}
  }

  // Postcode coverage checker
  var COVER=window.TECTORA_COVERAGE||{all:[],part:{},nearby:[]};
  document.querySelectorAll('[data-postcode-check]').forEach(function(box){
    var inp=box.querySelector('input'),btn=box.querySelector('button'),out=box.parentNode.querySelector('.pc-result');
    function run(){
      var v=(inp.value||'').toUpperCase().replace(/[^A-Z0-9]/g,''),full=v.match(/^([A-Z]{1,2}\d[A-Z\d]?)\d[A-Z]{2}$/),d=full?full[1]:v,m=d.match(/^([A-Z]{1,2})(\d{1,2})[A-Z]?$/);
      out.className='pc-result';
      if(!v){return;}
      if(!m){out.classList.add('maybe');out.textContent='Please enter a UK postcode, such as SW1A 1AA, or the first half of one.';return;}
      var a=m[1],n=+m[2];
      if(COVER.all.indexOf(a)>-1||(COVER.part[a]||[]).indexOf(n)>-1){out.classList.add('ok');out.innerHTML='Yes, we carry out on-site work in '+d+'. <a href="'+box.dataset.quote+'">Get a quote</a>';}
      else if(COVER.nearby.indexOf(a)>-1){out.classList.add('maybe');out.textContent=d+' is close to our area. Send us the details and we\'ll confirm. Our remote services are available UK-wide.';}
      else{out.classList.add('no');out.textContent=d+' is outside our area for on-site work, but design, CAD, estimating and AI setup are available UK-wide.';}
    }
    btn.addEventListener('click',run);inp.addEventListener('keydown',function(e){if(e.key==='Enter'){e.preventDefault();run();}});
  });

  // Before / after sliders
  document.querySelectorAll('.ba').forEach(function(b){
    var r=b.querySelector('input[type=range]'),a=b.querySelector('.after');
    if(r&&a){r.addEventListener('input',function(){a.style.clipPath='inset(0 0 0 '+r.value+'%)';});}
  });

  // Retrofit readiness checker
  var quiz=document.getElementById('quiz');
  if(quiz){
    quiz.addEventListener('submit',function(e){
      e.preventDefault();
      var f=new FormData(quiz),v=function(k){return f.get(k)||'';};
      var recs=[];
      if(v('draughts')==='yes'||v('draughts')==='some')recs.push(['Draught-proofing','Sealing doors, windows, letterbox, loft hatch and floor gaps is usually the quickest place to start.']);
      if(v('loft')==='none'||v('loft')==='thin'||v('loft')==='unknown')recs.push(['Loft insulation top-up','Topping loft insulation up to 270 mm and sealing the hatch cuts heat loss through the roof.']);
      if(v('windows')==='single')recs.push(['Warm Room glazing','Secondary glazing plus draught-proofing makes one room noticeably warmer without replacing windows.']);
      if(v('owner')==='landlord')recs.push(['EPC C plan','We plan the most cost-effective measures to reach EPC C and can manage the work.']);
      if(v('age')==='pre1930'||v('age')==='1930-1975'||v('epc')==='EFG'||v('epc')==='unknown')recs.push(['Whole-home energy plan','Older or lower-rated homes benefit from a properly sequenced plan, so measures work together and avoid damp problems.']);
      recs.unshift(['Homeowner Eco Check','A desktop review of your EPC, photos and bills, giving ranked measures, costs and any funding worth checking. Fee credited against larger packages.']);
      var html='<h3>Suggested next steps</h3><ol>';
      recs.forEach(function(r){html+='<li><strong>'+r[0]+'</strong>: '+r[1]+' <a href="'+quiz.dataset.quote+'?service='+encodeURIComponent(r[0])+'">Get a quote</a></li>';});
      html+='</ol><p class="note">This is general guidance, not a survey. Funding eligibility depends on your circumstances; we\'ll check what applies.</p>';
      var res=document.getElementById('quiz-result');res.innerHTML=html;res.style.display='block';res.scrollIntoView({behavior:'smooth',block:'start'});
    });
  }

  // Coverage map
  var m=document.getElementById('map');
  if(m&&window.L&&window.TECTORA_AREAS){
    var map=L.map(m,{scrollWheelZoom:false});
    L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png',{maxZoom:18,attribution:'&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'}).addTo(map);
    var focus=m.dataset.focus||'';
    var layer=L.geoJSON(window.TECTORA_AREAS,{
      filter:function(f){return f.properties.zone==='coverage'||f.properties.name===focus;},
      style:function(f){return f.properties.zone==='coverage'?{color:'#d62828',weight:2.5,fillColor:'#d62828',fillOpacity:.05}:{color:'#d62828',weight:3,fillColor:'#d62828',fillOpacity:.22};},
      interactive:false}).addTo(map);
    var target=layer;
    if(focus){layer.eachLayer(function(l){if(l.feature.properties.name===focus)target=l;});}
    map.fitBounds(target.getBounds(),{padding:[20,20]});
  }

  // Enquiry forms: send to Forminit in the background, retry once if it doesn't answer, then show the thank-you page.
  // Success is only shown when the service confirms it has the enquiry.
  if(!document.body.hasAttribute('data-draft')&&window.fetch&&window.FormData){document.querySelectorAll('form[action*="forminit.com/f/"]').forEach(function(f){
    f.addEventListener('submit',function(e){
      e.preventDefault();
      if(f.dataset.busy){return;}
      var btn=f.querySelector('button[type=submit]'),label=btn.textContent,note=f.querySelector('.form-note'),size=0;
      if(!note){note=document.createElement('div');note.className='form-note';note.setAttribute('role','status');f.appendChild(note);}
      // Forminit reads the type of each field from its name
      var data=new FormData();
      new FormData(f).forEach(function(v,k){
        if(k==='_gotcha'){data.append(k,v);return;}
        if(typeof v!=='string'){if(v.size){size+=v.size;data.append('fi-file-'+k,v,v.name);}return;}
        v=v.trim();
        if(v){data.append(k==='email'?'fi-sender-email':'fi-text-'+(k==='_subject'?'enquiry':k),v);}
      });
      if(size>20*1048576){note.textContent='Your files are over 20 MB in total. Please choose fewer or smaller files.';return;}
      f.dataset.busy='1';btn.disabled=true;btn.textContent='Sending\u2026';note.textContent='';
      var send=function(){
        var ctl=window.AbortController?new AbortController():null,timer=setTimeout(function(){if(ctl){ctl.abort();}},size?60000:20000);
        return fetch(f.action,{method:'POST',body:data,headers:{Accept:'application/json'},signal:ctl?ctl.signal:undefined})
          .then(function(r){return r.json().catch(function(){return {};}).then(function(d){if(r.ok&&d.success===true){return;}throw {status:r.status,code:d.error||''};});})
          .then(function(){clearTimeout(timer);},function(err){clearTimeout(timer);throw err;});
      };
      send().catch(function(err){
        // Trying again can't help if the enquiry itself was refused
        if(err.status>=400&&err.status<500&&err.status!==429){throw err;}
        return new Promise(function(done){setTimeout(done,6000);}).then(send);
      }).then(function(){
        // Google Ads counts visits to /thank-you.html as quote requests, so sign-ups that aren't enquiries go to their own page
        location.href=/partner|waiting/i.test((f.querySelector('[name=_subject]')||{}).value||'')?'/message-sent.html':'/thank-you.html';},function(err){
        delete f.dataset.busy;btn.disabled=false;btn.textContent=label;
        note.innerHTML=/FORMAT_EMAIL/.test(err.code||'')?'Please check your email address and send again.':'Sorry, something went wrong at our end. Please try again, or call us on <a href="tel:+447414554188">07414 554188</a>.';
      });
    });});}

  // Cookie choice. Nothing from Google loads unless the visitor accepts, and the answer is asked for again after six months.
  var GA=document.body.getAttribute('data-ga'),KEY='tectora-cookies';
  if(GA){
    var saved=function(){try{var c=JSON.parse(localStorage.getItem(KEY));return c&&Date.now()-c.t<15778800000?c.v:'';}catch(e){return '';}};
    var save=function(v){try{localStorage.setItem(KEY,JSON.stringify({v:v,t:Date.now()}));}catch(e){}};
    var gtag=function(){window.dataLayer.push(arguments);};
    var allow=function(on){var g=on?'granted':'denied';return {analytics_storage:g,ad_storage:g,ad_user_data:g,ad_personalization:'denied'};};
    var start=function(){
      window['ga-disable-'+GA]=false;
      if(window.TECTORA_GA===undefined){
        window.dataLayer=window.dataLayer||[];
        gtag('consent','default',allow(true));
        gtag('js',new Date());
        gtag('config',GA,{allow_google_signals:false,allow_ad_personalization_signals:false});
        var s=document.createElement('script');s.async=true;s.src='https://www.googletagmanager.com/gtag/js?id='+GA;document.head.appendChild(s);
      }else if(!window.TECTORA_GA){gtag('consent','update',allow(true));}
      window.TECTORA_GA=true;
    };
    var stop=function(){
      if(window.TECTORA_GA){window['ga-disable-'+GA]=true;gtag('consent','update',allow(false));window.TECTORA_GA=false;}
      document.cookie.split(';').forEach(function(c){
        var k=c.split('=')[0].trim();if(!/^_(ga|gcl|gid)/.test(k)){return;}
        var h=location.hostname.split('.');
        document.cookie=k+'=;path=/;max-age=0';
        while(h.length>1){document.cookie=k+'=;path=/;max-age=0;domain=.'+h.join('.');h.shift();}
      });
    };
    var ask=function(focus){
      var old=document.querySelector('.cookies');if(old){old.remove();}
      var box=document.createElement('section'),now=saved();box.className='cookies';box.setAttribute('aria-label','Cookies');box.tabIndex=-1;
      box.innerHTML='<p><strong>Can we use analytics cookies?</strong> Google Analytics would show us how people use this site and whether our adverts lead to enquiries. The site works the same either way. <a href="/privacy.html#cookies">Read more</a></p>'+(now?'<p>You '+(now==='yes'?'accepted':'refused')+' last time.</p>':'')+'<div><button type="button" class="btn btn-dark btn-sm" data-c="yes">Accept</button><button type="button" class="btn btn-dark btn-sm" data-c="no">Refuse</button></div>';
      box.addEventListener('click',function(e){
        var v=e.target.getAttribute('data-c');if(!v){return;}
        save(v);box.remove();if(v==='yes'){start();}else{stop();}
        if(focus){focus.focus();}
      });
      document.body.insertBefore(box,document.body.firstChild);
      if(focus){box.focus();}
    };
    document.querySelectorAll('[data-cookies]').forEach(function(b){b.hidden=false;b.addEventListener('click',function(){ask(b);});});
    var choice=saved();if(choice==='yes'){start();}else if(!choice){ask();}
  }

  // Draft preview only: forms are not sent
  if(document.body.hasAttribute('data-draft')){document.querySelectorAll('form[action]').forEach(function(f){f.addEventListener('submit',function(e){
    e.preventDefault();var n=f.querySelector('.draft-note')||f.appendChild(document.createElement('p'));n.className='draft-note';n.textContent='This is a draft, so nothing was sent. On the live site this goes to info@tectoraprojects.co.uk.';});});}
})();
