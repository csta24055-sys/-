SUBS=[("r[-1]-b<(max(r[i:])-b)/4","r[-1]*4<max(r[i:])+3*b"),("min(r[i:i+4])>b*1.12","min(r[i:i+4])/b>1.12"),
("l='step_stable';j=o[i]","j=o[i];l='step_stable'"),("n//200+1","1+n//200"),("i*3//4","3*i//4")]
