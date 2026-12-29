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

  // Enquiry forms: send in the background. If the form service fails, keep what was typed and offer email or WhatsApp.
  if(!document.body.hasAttribute('data-draft')&&window.fetch&&window.FormData){document.querySelectorAll('form[action*="formsubmit.co"]').forEach(function(f){
    f.addEventListener('submit',function(e){
      var files=[].some.call(f.querySelectorAll('input[type=file]'),function(i){return i.files.length;});
      e.preventDefault();
      if(f.dataset.busy){return;}
      var btn=f.querySelector('button[type=submit]'),label=btn.textContent,note=f.querySelector('.form-note'),ctl=window.AbortController?new AbortController():null;
      if(!note){note=document.createElement('div');note.className='form-note';note.setAttribute('role','status');f.appendChild(note);}
      f.dataset.busy='1';btn.disabled=true;btn.textContent=files?'Sending your photos':'Sending';note.textContent='';
      // Offer WhatsApp and email while still trying, then again if the form fails
      var offer=function(msg){
        var lines=[];
        new FormData(f).forEach(function(v,k){if(typeof v==='string'&&v&&k.charAt(0)!=='_'&&k!=='consent'){lines.push(k.replace(/_/g,' ')+': '+v);}});
        var text=encodeURIComponent(lines.join('\n')),subject=encodeURIComponent(f.querySelector('[name=_subject]').value);
        note.innerHTML=msg+' '+(files?'and attach your photos':'and add any photos')+' there:<span class="btn-row"><a class="btn btn-dark btn-sm" href="https://wa.me/447414554188?text='+text+'">Send by WhatsApp</a><a class="btn btn-line btn-sm" href="mailto:info@tectoraprojects.co.uk?subject='+subject+'&body='+text+'">Send by email</a></span>Or call <a href="tel:+447414554188">07414 554188</a>.';
      };
      var slow=setTimeout(function(){offer('<b>This is taking longer than usual.</b> We\'re still sending it, and it may already have reached us. You can wait, or to be sure, send your details another way');},10000);
      var timer=setTimeout(function(){if(ctl){ctl.abort();}},files?60000:20000);
      fetch(f.action.replace('formsubmit.co/','formsubmit.co/ajax/'),{method:'POST',body:new FormData(f),headers:{Accept:'application/json'},signal:ctl?ctl.signal:undefined})
        .then(function(r){if(!r.ok){throw 'refused';}return r.json();})
        .then(function(d){if(String(d.success)!=='true'){throw 'refused';}location.href=f.querySelector('[name=_next]').value;})
        .catch(function(why){
          // FormSubmit can deliver an enquiry without ever answering, so only say it failed when it was refused
          offer(why==='refused'?'<b>Sorry, the form didn\'t send.</b> Your details are still here. Please send them another way':'<b>We couldn\'t confirm that your form arrived.</b> It may have reached us, so there\'s no need to press send again. To be sure, send your details another way');
        })
        .then(function(){clearTimeout(timer);clearTimeout(slow);delete f.dataset.busy;btn.disabled=false;btn.textContent=label;});
    });});}

  // Draft preview only: forms are not sent
  if(document.body.hasAttribute('data-draft')){document.querySelectorAll('form[action]').forEach(function(f){f.addEventListener('submit',function(e){
    e.preventDefault();var n=f.querySelector('.draft-note')||f.appendChild(document.createElement('p'));n.className='draft-note';n.textContent='This is a draft, so nothing was sent. On the live site this goes to info@tectoraprojects.co.uk.';});});}
})();
