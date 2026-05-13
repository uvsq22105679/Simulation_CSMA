import random as rd
import matplotlib.pyplot as plt

'''
gere les differents évenements, ici on a soit une arrivee d'un nouveau paquet , 
                                            soit une possibilité d'envoie de paquet.
'''

class Evenement:
    def __init__(self,date,type,station):
        self.date=date
        self.type=type
        self.station=station


'''
    class station qui represente une station, avec une file d'attente
'''

class Station():
    def __init__(self,K,lambdaa,n,to=1):
        self.n=n
        self.k=K
        self.lambdaa=lambdaa
        self.buffer=[]
        self.etat=1
        self.to=to
        
    
    def tentative(self,envoie,t):
        """la fonction gere la tentative d'envoie si echouer on recalcule le temps de backoff
    sinon on renitinialise l'etat a 1,ce qui signifie que le paquet a ete envoyer avec succes et on le supprimer de la file

        """
        if envoie==False:
            self.etat+=1
            return t+rd.expovariate(1/((2**self.etat)*self.to))
        else:
            self.buffer.pop(0)
            self.etat=1
          
            
    
            
    def ajout_paquet(self,paquet):
        """ajout du nouveau paquet arrive
    """
        global paquets_perdus
        if len(self.buffer)==0:
            self.buffer.append(paquet)
        elif len(self.buffer)>=self.k:
            paquets_perdus+=1
        else:
            self.buffer.append(paquet)

class Paquet():
    def __init__(self):
       pass

'''
Fonctions principale qui gere la simulation
on parcours l'echeancier
'''

def simulation(N,K,L,T_max,to=1,seed=None): 
    
    if seed is not None:
        rd.seed(seed)  
         
    global paquets_perdus
    paquets_transmis_total=0
    paquets_perdus=0
    paquet_total=0

    dico_debit={}
    dico_perte={}
    dico_buffer={}
    
    canal_libre=float('-inf')
    # creation des stations
    stations=[Station(K,L,i,to) for i in range(N)]
    # creation de l'echeancier
    echeancier=[]
    
    # ajout du premier paquet pour chaque station
    for stat in stations:
        t_arrivee = rd.expovariate(stat.lambdaa)
        echeancier.append(Evenement(t_arrivee, "arrivee", stat))
    # trie en fonction du temps car il se peut que l'attribution etait pas dans l'ordre car fonction expo
    echeancier.sort(key=lambda e: e.date)  


    while echeancier:
        evt=echeancier.pop(0)
        
        # mise a jour du temps
        T=evt.date
        if T>T_max:
            break
        
        match evt.type:

            # arrivée de nouveau paquets
            case "arrivee":
                stat=evt.station
                paquet_total+=1
                stat.ajout_paquet(Paquet())

                #  créer événement "pret" si c'est le 1er paquet
                if len(stat.buffer)==1:
                    echeancier.append(Evenement(T,"pret",stat))

                # definit temps auquel le prochain paquet va arrive
                t_suiv = T + rd.expovariate(stat.lambdaa)
                echeancier.append(Evenement(t_suiv,"arrivee",stat))

            # station prete a emmetre: son backoff est dans la fenetre de temps actuel
            case "pret":
                stat=evt.station  
                # si il ne lui reste en realite plus rien a envoyer
                if len(stat.buffer)==0:
                    pass  
                
                # si le canal n'est pas encore libre
                elif canal_libre>T:
                    # Envoie reporter
                    echeancier.append(Evenement(canal_libre,"pret",stat))

                else:
                    # si canal libre on cherche si il y a des collisions dans la fenêtre [T, T+1]
                    # liste des stations qui peuvent envoyer dans cette intervalle de temps
                    temp=[stat]
                    for ev in echeancier:
                        if ev.type=="pret" and ev.date < T+1 and ev.station is not stat and len(ev.station.buffer)>0:
                            temp.append(ev.station)  
                    # le canal avance par une unite de temps donc le met a jour avec T+1
                    canal_libre=T+1
                    
                    # s'il y a une seule station elle peut envoyer avec succes
                    if len(temp)==1:
                        stat.tentative(True,T)
                        paquets_transmis_total+=1
                        if stat.buffer:
                            # s'il reste encore des paquets a envoyer pour cette station elle peut envoyer direct apres
                            echeancier.append(Evenement(T+1,"pret",stat))
                    else:
                        # print(f"Collision à T={T}, {len(temp)} stations")
                        # si il y a collision on retire les événements "pret" en collision de l'échéancier et on leur attribue un nouveau backoff
                        echeancier=[e for e in echeancier
                                    if not (e.type=="pret" and e.date < T+1)]
                        for st in temp:
                            t_bo=st.tentative(False,T+1)
                            echeancier.append(Evenement(t_bo,"pret",st))

        # trier après chaque modification
        echeancier.sort(key=lambda e: e.date)

        if T>0:
            dico_debit[T]=paquets_transmis_total/T
            dico_perte[T]=paquets_perdus/paquet_total if paquet_total>0 else 0
            dico_buffer[T]=sum(len(s.buffer) for s in stations)/N

    return dico_debit,dico_perte,dico_buffer

if __name__ == "__main__":
    d,p,b = simulation(N=5,K=10,L=0.1,T_max=2000,seed=42)
    temps=sorted(d.keys())
    print(f"Débit final : {d[temps[-1]]:.4f}")
    print(f"Taux de perte final : {p[temps[-1]]:.4f}")
    print(f"Buffer moyen final : {b[temps[-1]]:.4f}")