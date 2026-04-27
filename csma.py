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


    def set_back_off(self,nv_back_off):
        self.back_off=nv_back_off
    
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
        else:
            self.buffer.append(paquet)
            if self.back_off==float('inf'):
                self.back_off=t
        self.prochain_arrive=t+rd.expovariate(self.lambdaa)
        
    
      

class Paquet():
    def __init__(self):
       pass
        

def main(N,K,L,T_max,to=1,seed=None): 
    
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
    stations=[Station(K,L,i,to) for i in range(N)]

    T=0
    while T<=T_max:
        # ancien_t=T
        paquets_transmis=0
        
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
                    stat.tentative(False,T)
        # cas ou il y a des stations sui veulent envoyer mais le canal n'est pas libre
        elif len(temp)>=1 and canal_libre>T:
            for stat in temp:
                stat.set_back_off(canal_libre)
                
            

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

        if prochain_t <= T-1e-9:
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
        



