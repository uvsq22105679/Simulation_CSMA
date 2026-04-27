from csma import Paquet,Station,main
import matplotlib.pyplot as plt
import numpy as np

# debit,_,_=main(10,10,0.5,5000,1,40)

lambdas=[0.05,0.1,0.15,0.2,0.25,0.3,0.35,0.4,0.45,0.50,0.55,
         0.6,0.65,0.7,0.75,0.8,0.85,0.9,0.95,1]
dico_d={}
for l in lambdas:
    debit,_,_=main(10,10,l,5000,1)
    keys = sorted(debit.keys())
    derniers = keys[int(len(keys) * 0.8):]
    val_d = sum(debit[k] for k in derniers) / len(derniers)
    dico_d[l] = val_d
    print(f"Pour lambda = {l} la valeur de convergence d est {val_d}")
print(dico_d)
plt.figure(figsize=(10, 5))
plt.plot( list(dico_d.keys()),list(dico_d.values()))
plt.title("Variation en fonction de lambda")
plt.xlabel("lambda")
plt.ylabel("Convergence")
plt.grid()
plt.show()
