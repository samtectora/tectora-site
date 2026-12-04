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
    var p=new URLSearchParams(location.search).get('service');
    if(p){
      var found=false;
      for(var i=0;i<sel.options.length;i++){if(sel.options[i].value===p){sel.selectedIndex=i;found=true;break;}}
      if(!found){var o=document.createElement('option');o.value=p;o.textContent=p;o.selected=true;sel.appendChild(o);}
    }
    var area=new URLSearchParams(location.search).get('area');
    var pcf=document.getElementById('postcode-field');
    if(area&&pcf){pcf.placeholder='e.g. '+area;}
  }

  // Postcode coverage checker
  var COVER=window.TECTORA_COVERAGE||{core:[],outer:[]};
  function norm(v){return (v||'').toUpperCase().replace(/\s+/g,'');}
  function district(v){v=norm(v);if(v.length>4){v=v.slice(0,v.length-3);}return v;} // strip inward code if full postcode
  document.querySelectorAll('[data-postcode-check]').forEach(function(box){
    var inp=box.querySelector('input'),btn=box.querySelector('button'),out=box.parentNode.querySelector('.pc-result');
    function run(){
      var d=district(inp.value);out.className='pc-result';
      if(!d){return;}
      var area=d.match(/^[A-Z]+/);area=area?area[0]:'';
      if(COVER.core.indexOf(d)>-1){out.classList.add('ok');out.innerHTML='Yes — '+d+' is in our core area for on-site work. <a href="'+box.dataset.quote+'?postcode='+encodeURIComponent(inp.value)+'">Get a quote →</a>';}
      else if(COVER.outer.indexOf(d)>-1){out.classList.add('ok');out.innerHTML='Yes — '+d+' is in our extended area just outside the M25. <a href="'+box.dataset.quote+'">Get a quote →</a>';}
      else if(COVER.nearby.indexOf(area)>-1){out.classList.add('maybe');out.innerHTML=d+' is near our area. Send us the details and we\'ll confirm. Design, CAD and estimating are available UK-wide.';}
      else{out.classList.add('no');out.innerHTML=d+' is outside our area for on-site work, but our design, CAD, estimating and Eco Check services are fully remote and available UK-wide.';}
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
      if(v('draughts')==='yes'||v('draughts')==='some')recs.push(['Winter Draught-Proof','Sealing doors, windows, letterbox, loft hatch and floor gaps is the cheapest, fastest win.']);
      if(v('loft')==='none'||v('loft')==='thin'||v('loft')==='unknown')recs.push(['Loft Top-Up','Topping loft insulation up to 270 mm and sealing the hatch cuts heat loss through the roof.']);
      if(v('windows')==='single')recs.push(['Warm Room','Secondary glazing plus draught-proofing makes one room noticeably warmer without replacing windows.']);
      if(v('owner')==='landlord')recs.push(['Landlord EPC C Compliance','We plan the most cost-effective measures to reach EPC C and coordinate the works.']);
      if(v('age')==='pre1930'||v('age')==='1930-1975'||v('epc')==='EFG'||v('epc')==='unknown')recs.push(['Whole-House Retrofit Plan','Older or lower-rated homes benefit from a properly sequenced plan, so measures work together and avoid damp problems.']);
      recs.unshift(['Eco Check','A desktop review of your EPC, photos and bills, giving ranked measures, costs and any funding worth checking. Fee credited against larger packages.']);
      var html='<h3>Suggested next steps</h3><ol>';
      recs.forEach(function(r){html+='<li><strong>'+r[0]+'</strong> — '+r[1]+' <a href="'+quiz.dataset.quote+'?service='+encodeURIComponent(r[0])+'">Get a quote</a></li>';});
      html+='</ol><p class="note">This is general guidance, not a survey. Funding eligibility depends on your circumstances; we\'ll check what applies.</p>';
      var res=document.getElementById('quiz-result');res.innerHTML=html;res.style.display='block';res.scrollIntoView({behavior:'smooth',block:'start'});
    });
  }

  // Coverage map
  var m=document.getElementById('map');
  if(m&&window.L&&window.TECTORA_AREAS){
    var map=L.map(m,{scrollWheelZoom:false});
    L.tileLayer('https://{s}.basemaps.cartocdn.com/light_all/{z}/{x}/{y}{r}.png',{maxZoom:18,attribution:'&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors &copy; <a href="https://carto.com/attributions">CARTO</a>'}).addTo(map);
    var focus=m.dataset.focus||'',base=m.dataset.base||'';
    var layer=L.geoJSON(window.TECTORA_AREAS,{
      style:function(f){var o=f.properties.zone==='outer',hit=focus&&f.properties.name===focus;
        return {color:'#d62828',weight:hit?4:2.2,dashArray:o?'7 6':null,fillColor:'#d62828',fillOpacity:hit?.22:(o?.04:.08)};},
      onEachFeature:function(f,l){
        var slug=f.properties.name.toLowerCase().replace(/&/g,'and').replace(/[^a-z0-9]+/g,'-').replace(/(^-|-$)/g,'');
        l.bindPopup('<strong>'+f.properties.name+'</strong><br>'+(f.properties.zone==='outer'?'Just outside the M25':'London borough')+'<br><a href="'+base+'areas/'+slug+'.html">Services in '+f.properties.name+' →</a>');
        l.on('mouseover',function(){l.setStyle({fillOpacity:.25})});
        l.on('mouseout',function(){layer.resetStyle(l)});
      }}).addTo(map);
    var target=layer;
    if(focus){layer.eachLayer(function(l){if(l.feature.properties.name===focus)target=l;});}
    map.fitBounds(target.getBounds(),{padding:[20,20]});
  }
})();
