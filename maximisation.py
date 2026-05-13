# from csma import Paquet,Station,simulation
# import matplotlib.pyplot as plt
# import numpy as np


# N=200
# dico_d={}

# for n in range(0,N,10):
#     if n==0:
#         continue
#     print(n)
#     temp=[]
#     for _ in range(3):
#         debit,_,_=simulation(n,10,0.5,5000,1)
#         keys = sorted(debit.keys())
#         derniers = keys[int(len(keys) * 0.8):]
#         val_d = sum(debit[k] for k in derniers) / len(derniers)
#         temp.append(val_d)
#     dico_d[n] = (float(np.mean(temp)),float(np.std(temp)))
#     # print(f"Pour le nombre de station = {n} la valeur de convergence d est {val_d}")
# # print(dico_d)
# intervalles={}
# for key,values in dico_d.items():
#     moyenne,ecart_type=values
#     val=1.96*(ecart_type/(30**0.5))
#     intervalles[key]=((moyenne-val,moyenne+val))
# # print(intervalles)
# max_borne_inf=-1
# meilleur_n=None
# for key,value in intervalles.items():
#     borne_inf,borne_sup=value
#     if borne_inf>max_borne_inf:
#         max_borne_inf=borne_inf
#         meilleur_n=key
# # print(dico_d)
# # print(intervalles)     
# # print(n_max)
# print(f"Le meilleur N est {meilleur_n} avec une borne basse de {max_borne_inf:.4f}")

# ns = list(intervalles.keys())
# moyennes = [dico_d[n][0] for n in ns]

# plt.figure(figsize=(10, 5))
# plt.plot(ns, moyennes, marker='o')
# plt.title("Débit moyen en fonction de N")
# plt.xlabel("N")
# plt.ylabel("Débit moyen")
# plt.grid()
# plt.show()

from csma import Paquet, Station, simulation
import matplotlib.pyplot as plt
import numpy as np

N_max = 100
NB_RUNS = 30
dico_d = {}

for n in range(0, N_max, 10):
    if n == 0:
        continue
    print(f"Simulation pour N={n}...")
    temp = []
    for _ in range(NB_RUNS):  # FIX 1 : 30 runs
        debit, _, _ = simulation(n, 10, 0.5, 5000, 1)
        keys = sorted(debit.keys())
        derniers = keys[int(len(keys) * 0.8):]
        val_d = sum(debit[k] for k in derniers) / len(derniers)
        temp.append(val_d)
    dico_d[n] = (float(np.mean(temp)), float(np.std(temp)))

# Calcul des intervalles de confiance
intervalles = {}
for key, values in dico_d.items():
    moyenne, ecart_type = values
    val = 1.96 * (ecart_type / (NB_RUNS ** 0.5))  # FIX 1 : NB_RUNS cohérent
    intervalles[key] = (moyenne - val, moyenne + val)

# Trouver le meilleur N
max_borne_inf = -1
meilleur_n = None
for key, value in intervalles.items():
    borne_inf, borne_sup = value
    if borne_inf > max_borne_inf:
        max_borne_inf = borne_inf
        meilleur_n = key

print(f"Le meilleur N est {meilleur_n} avec une borne basse de {max_borne_inf:.4f}")

# FIX 2 : tracer avec les intervalles de confiance
ns = list(intervalles.keys())
moyennes = [dico_d[n][0] for n in ns]
bornes_inf = [intervalles[n][0] for n in ns]
bornes_sup = [intervalles[n][1] for n in ns]

plt.figure(figsize=(10, 5))
plt.plot(ns, moyennes, marker='o', label="Débit moyen")
plt.fill_between(ns, bornes_inf, bornes_sup, alpha=0.2, label="IC 95%")
plt.axvline(meilleur_n, color='red', linestyle='--', label=f"N optimal = {meilleur_n}")
plt.title("Débit moyen en fonction de N avec IC à 95%")
plt.xlabel("N")
plt.ylabel("Débit moyen")
plt.legend()
plt.grid()
plt.show()
