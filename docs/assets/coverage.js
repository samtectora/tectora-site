/* Postcode areas for the "Do we cover you?" checker. Ask Claude to add or remove any.
   all: every district in the postcode area is covered. part: only the listed district numbers. */
window.TECTORA_COVERAGE={
  all:['E','EC','N','NW','SE','SW','W','WC','BR','CR','HA','KT','SM','TW','UB','WD'],
  part:{DA:[5,6,7,8,14,15,16,17,18],EN:[1,2,3,4,5,6],IG:[1,2,3,4,5,6,7,8,11],RM:[1,2,3,4,5,6,7,8,9,10,11,12,13,14],
        SL:[0,1,2,3,4,5,6,9,95],HP:[9],GU:[21,22,23,24,25],RH:[1,2,3,4,5]},
  nearby:['DA','EN','IG','RM','SL','HP','GU','RH','AL','TN','CM','LU','RG']
};
