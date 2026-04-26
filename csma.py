import random as rd
import matplotlib.pyplot as plt

class Station():
    def __init__(self,K,lambdaa,n,to=1):
        self.n=n
        self.k=K
        self.lambdaa=lambdaa
        self.buffer=[]
        self.etat=1
        self.back_off=float('inf')
        self.to=to
        self.prochain_arrive=rd.expovariate(self.lambdaa)

    def get_back_off(self):
        return self.back_off
    
    def tentative(self,envoie,t):
        if envoie==False:
            self.back_off=t+rd.expovariate(1/((2**self.etat)*self.to))
            self.etat+=1
        else:
            self.buffer.pop(0)
            self.etat=1
            self.back_off=float('inf')
            
    
    def ajout_paquet(self,paquet,t):
        global paquets_perdus

        if len(self.buffer)==0:
            self.buffer.append(paquet)
            self.back_off=t
            
        elif len(self.buffer)>=self.k:
            paquets_perdus+=1
            # self.prochain_arrive = t + rd.expovariate(self.lambdaa)
        else:
            self.buffer.append(paquet)
            if self.back_off==float('inf'):
                self.back_off=t
        self.prochain_arrive=t+rd.expovariate(self.lambdaa)
        
    
      


class Paquet():
    def __init__(self):
        self.tentative=0 
        

def calcule(N,K,L,T_max,to=1):   
    global paquets_perdus

    
    paquets_transmis_total=0
    paquets_perdus=0


    dico_debit={}
    dico_perte={}
    dico_buffer={}
    canal_libre=float('-inf')
    paquet_total=0
    
    stations=[Station(K,L,i,to) for i in range(N)]

    T=0
    while T<=T_max:
        # ancien_t=T
        paquets_transmis=0

        # temps_arrivees_paquets=[stat.prochain_arrive for stat in stations]
        
        # gestion des nouveaux paquets à ajouter
        for stat in stations:
            while stat.prochain_arrive<=T:
                paquet_total+=1
                stat.ajout_paquet(Paquet(),T)
                
                
        # gestion des envoies
        temp=[]
        for stat in stations:
            # station pour lesquels le back off leur permet d'envoyer
            if stat.back_off<=T and len(stat.buffer)>0:
                temp.append(stat)
    # cas ou le canal est libre (aucun station n'est entrain d'envoyer)
    
        if len(temp)>=1 and canal_libre<=T:
            # cas ou il y a une seule station qui veut envoyer et le canal est libre
            if len(temp)==1:
                temp[0].tentative(True,T)
                paquets_transmis += 1
                canal_libre=T+1
            else:
                # le canal est libre mais plus d'une station veut envoyer -> collision
                for stat in temp:
                    stat.tentavie(False,T)
        # cas ou il y a des stations sui veulent envoyer mais le canal n'est pas libre
        elif len(temp)>=1 and canal_libre>T:
            for i,stat in enumerate(temp):
                stat.tentative(False,T)
            

        paquets_transmis_total+=paquets_transmis
        
        # Mise ajout du temps
        temps_arrivees_paquets=[stat.prochain_arrive for stat in stations]
        prochaine_arrive=min(temps_arrivees_paquets)
        stations_actives=[stat for stat in stations if len(stat.buffer)>0]
        prochain_back_off=min([stat.back_off for stat in stations_actives],default=float('inf'))
        
        if canal_libre > T:
            tps_canal_libre =canal_libre
        else :
            tps_canal_libre=float('inf')
            
        prochain_t = min(prochaine_arrive, prochain_back_off, tps_canal_libre)
        if prochain_t <= T:
            raise Exception(f"Erreur :  prochain_t={prochain_t} <= T={T}, boucle infinie détectée")

        
        dico_debit[T]=paquets_transmis_total/T if T>0 else 0

        dico_perte[T]=paquets_perdus/paquet_total  if paquet_total>0 else 0
        paquets_buffer=0
        for stat in stations:
            paquets_buffer+=len(stat.buffer)
        dico_buffer[T]=paquets_buffer/ N
        T=prochain_t
    return dico_debit,dico_perte,dico_buffer

        
        
    
    # print("debogage",paquets_transmis_total,paquets_perdus,paquet_total)
    # print(paquets_transmis_total + paquets_perdus +paquets_buffer == paquet_total)
    
    # print(paquets_buffer)
    # print(paquet_total -paquets_transmis_total- paquets_perdus)
        




# d_d,d_p,d_b=calcule(10,10,0.5,5000,1)

# -----------------------------------------------
# Courbe n(t)/
# -----------------------------------------------


# temps = sorted(d_d.keys())
# paquets = [d_d[t] for t in temps if t > 10]
# temps = [t for t in temps if t > 10]

# plt.figure(figsize=(10, 5))
# plt.plot(temps, paquets)
# plt.title("Simulation d'accès au canal avec collisions")
# plt.xlabel("Temps")
# plt.ylabel("Paquets transmis")
# plt.grid()
# plt.show()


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
liste_n=[1,5,10,15,20,50]

dico_d={}
# for n in liste_n:
#     debit,_,_=calcule(10,10,n,50000,1)
#     val_d=debit[max(debit.keys())]
#     dico_d[n]=val_d
#     print(f"Pour lambda = {n} la valeur de convergence d est {val_d}")




def calcule_moyenne(K, L, N, T_max, to, nb_simulations=5):
    resultats = []
    for i in range(nb_simulations):
        print(i)
        debit, _, _ = calcule(K, L, N, T_max, to)
        resultats.append(debit[max(debit.keys())])
    return sum(resultats) / len(resultats)

for n in liste_n:
    print(n)
    val_d = calcule_moyenne(10, 0.3, n, 20000, 1, nb_simulations=5)
    dico_d[n] = val_d
    

plt.figure(figsize=(10, 5))
plt.plot(list(dico_d.keys()), list(dico_d.values()))
plt.title("Variation en fonction de n")
plt.xlabel("n")
plt.ylabel("Convergence")
plt.grid()
plt.show()
