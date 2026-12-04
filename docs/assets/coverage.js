/* Postcode districts for the "Do we cover you?" checker. Ask Claude to add or remove any. */
(function(){
  function range(p,a,b){var r=[];for(var i=a;i<=b;i++)r.push(p+i);return r;}
  window.TECTORA_COVERAGE={
    // Core on-site area: West & South West London boroughs
    core:[].concat(
      range('TW',1,14), range('KT',1,9), range('UB',1,11), range('SM',1,7),
      ['W3','W4','W5','W6','W7','W8','W10','W11','W12','W13','W14','W14'],
      ['SW3','SW5','SW6','SW7','SW10','SW11','SW12','SW13','SW14','SW15','SW17','SW18','SW19','SW20'],
      ['HA4','HA6']
    ),
    // Extended area just outside the M25 (west / south west)
    outer:[].concat(range('TW',15,20), range('KT',10,19), ['SL0','SL1','SL2','SL3','GU21','GU22','GU25']),
    // Postcode areas close enough to ask
    nearby:['SW','W','NW','KT','TW','UB','HA','SM','CR','SL','GU','RH','SE','WC','EC']
  };
})();
