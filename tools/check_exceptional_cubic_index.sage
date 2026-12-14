import json
R.<x>=ZZ[]
rows=[]
for pp,B,C in [(7,7,7),(7,7,49),(11,11,11),(11,11,121),(13,0,13),(13,0,169)]:
    f=x^3+B*x+C
    K.<a>=NumberField(f)
    D=ZZ(f.discriminant()); Df=ZZ(K.discriminant()); I2=ZZ(D//Df)
    row={
        'p':pp,'B':B,'C':C,'polynomial':str(f),'irreducible':bool(f.is_irreducible()),
        'v_p_S':Integer(3*B).valuation(pp),
        'v_p_T':Integer(27*C).valuation(pp),
        'v_p_poly_disc':D.valuation(pp),
        'v_p_field_disc':Df.valuation(pp),
        'v_p_index_squared':I2.valuation(pp),
        'poly_disc':D,'field_disc':Df,'index_squared':I2,
    }
    if row['v_p_index_squared'] != (2 if row['v_p_T']>=2 else 0):
        raise AssertionError(row)
    rows.append(row)
out={'schema':'exceptional-cubic-index-v1','rows':rows,
     'interpretation':'For p>3 and an exceptional ramified depressed cubic y^3+B*y+C with p|B, the p-index requires v_p(C)>=2, equivalently v_p(T)>=2; v_p(discriminant)>=2 alone is insufficient.'}
path='/home/ubuntu/repos/integer-factoring/evidence/exceptional-cubic-index.json'
open(path,'w').write(json.dumps(out,indent=2,sort_keys=True,default=lambda z:int(z) if hasattr(z,'__int__') else str(z))+'\n')
print(json.dumps(out,indent=2,sort_keys=True,default=lambda z:int(z) if hasattr(z,'__int__') else str(z)))
