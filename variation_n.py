from csma import Paquet,Station,main
import matplotlib.pyplot as plt
import numpy as np


liste_n=[1,5,10,15,20,25,30,35,40,45,50]
dico_d={}
for n in liste_n:
    debit,_,_=main(n,10,0.1,5000,1)
    keys = sorted(debit.keys())
    derniers = keys[int(len(keys) * 0.8):]
    val_d = sum(debit[k] for k in derniers) / len(derniers)
    dico_d[n] = val_d
    print(f"Pour le nombre de station = {n} la valeur de convergence d est {val_d}")
print(dico_d)
plt.figure(figsize=(10, 5))
plt.plot( list(dico_d.keys()),list(dico_d.values()))
plt.title("Variation en fonction de n")
plt.xlabel("n")
plt.ylabel("Convergence")
plt.grid()
plt.show()
