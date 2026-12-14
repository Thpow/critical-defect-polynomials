{
N=100160063;
c=9;m=79;A=18983;k=7;
if(A+2*c*m^4-k*N!=0,error("critical relation failed"));
f=A+12*c*m^2*x^2-16*c*m*x^3+6*c*x^4;
if(!polisirreducible(f),error("polynomial reducible"));
pd=poldisc(f);
fd=nfdisc(f);
idx2=pd/fd;
print("critical_relation_ok=1");
print("polynomial_irreducible=1");
print("poldisc=",pd);
print("poldisc_divisible_by_N2=",pd%(N^2)==0);
print("fielddisc=",fd);
print("index_square=",idx2);
print("factor_index_square=",factor(idx2));
print("factor_N=",factor(N));
print("hidden_index_gcd=",gcd(idx2,N));
print("field_hidden_valuation_10007=",valuation(fd,10007));
print("field_hidden_valuation_10009=",valuation(fd,10009));
quit
}
