
d_d,d_p,d_b=calcule(10,10,0.5,5000,1,40)

# -----------------------------------------------
# Courbe n(t)/
# -----------------------------------------------


temps = sorted(d_d.keys())
paquets = [d_d[t] for t in temps if t > 10]
temps = [t for t in temps if t > 10]

plt.figure(figsize=(10, 5))
plt.plot(temps, paquets)
plt.title("Simulation d'accès au canal avec collisions")
plt.xlabel("Temps")
plt.ylabel("Paquets transmis")
plt.grid()
plt.show()


# ----------------------------
# Courbe paquets perdus
# ----------------------------

# temps = sorted(d_p.keys())
# paquets = [d_p[t] for t in temps]
# temps = [t for t in temps ]


# plt.figure(figsize=(10, 5))
# plt.plot(temps, paquets)
# plt.title("Simulation de l'evolution des paquets perdus")
# plt.xlabel("Temps")
# plt.ylabel("Paquets perdus")
# plt.grid()
# plt.show()

# ------------------------------------------
# courbe arrivée des paquets
# -------------------------------------------
# temps = sorted(d_b.keys())
# paquets = [d_b[t] for t in temps ]
# temps = [t for t in temps ]


# plt.figure(figsize=(10, 5))
# plt.plot(temps, paquets)
# plt.title("Simulation de l'arrivée des paquets")
# plt.xlabel("Temps")
# plt.ylabel("Paquets dans buffer")
# # plt.ylim(8,10)
# plt.grid()
# plt.show()

# -----------------------------------------------
# courbe d(N,K,lambda,to) en faisant varier lambda
# ----------------------------------------------
# lambdas=[0.05,0.1,0.3,0.5,0.7,1]
# dico_d={}
# for l in lambdas:
#     debit,_,_=calcule(10,10,l,5000,1)
#     val_d=debit[max(debit.keys())]
#     dico_d[l]=val_d
#     print(f"Pour lambda = {l} la valeur de convergence d est {val_d}")


# plt.figure(figsize=(10, 5))
# plt.plot( list(dico_d.values()),list(dico_d.keys()))
# plt.title("Variation en fonction de lambda")
# plt.xlabel("lambda")
# plt.ylabel("Convergence")
# plt.grid()
# plt.show()


# -----------------------------------------------
# courbe d(N,K,lambda,to) en faisant varier N
# ----------------------------------------------
# liste_n=[1,5,10,15,20,50]

# dico_d={}
# for n in liste_n:
#     debit,_,_=calcule(10,10,n,50000,1)
#     val_d=debit[max(debit.keys())]
#     dico_d[n]=val_d
#     print(f"Pour lambda = {n} la valeur de convergence d est {val_d}")




# def calcule_moyenne(K, L, N, T_max, to, nb_simulations=5):
#     resultats = []
#     for i in range(nb_simulations):
#         print(i)
#         debit, _, _ = calcule(K, L, N, T_max, to)
#         resultats.append(debit[max(debit.keys())])
#     return sum(resultats) / len(resultats)

# for n in liste_n:
#     print(n)
#     val_d = calcule_moyenne(10, 0.3, n, 20000, 1, nb_simulations=5)
#     dico_d[n] = val_d
    

# plt.figure(figsize=(10, 5))
# plt.plot(list(dico_d.keys()), list(dico_d.values()))
# plt.title("Variation en fonction de n")
# plt.xlabel("n")
# plt.ylabel("Convergence")
# plt.grid()
# plt.show()
