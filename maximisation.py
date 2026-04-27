from csma import Paquet,Station,main
import matplotlib.pyplot as plt
import numpy as np


liste_n=[1,5,10,15,20,25,30,35,40,45,50]
dico_d={}

for n in liste_n:
    print(n)
    temp=[]
    for _ in range(30):
        debit,_,_=main(n,10,0.1,5000,1)
        keys = sorted(debit.keys())
        derniers = keys[int(len(keys) * 0.8):]
        val_d = sum(debit[k] for k in derniers) / len(derniers)
        temp.append(val_d)
    dico_d[n] = (float(np.mean(temp)),float(np.std(temp)))
    # print(f"Pour le nombre de station = {n} la valeur de convergence d est {val_d}")
# print(dico_d)
intervalles={}
for key,values in dico_d.items():
    moyenne,ecart_type=values
    val=1.96*(ecart_type/(30**0.5))
    intervalles[key]=((moyenne-val,moyenne+val))
# print(intervalles)
max_borne_inf=-1
meilleur_n=None
for key,value in intervalles.items():
    borne_inf,borne_sup=value
    if borne_inf>max_borne_inf:
        max_borne_inf=borne_inf
        meilleur_n=key
# print(dico_d)
# print(intervalles)     
# print(n_max)
print(f"Le meilleur N est {meilleur_n} avec une borne basse de {max_borne_inf:.4f}")
