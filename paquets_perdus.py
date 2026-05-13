
from csma import Paquet,Station,simulation
import matplotlib.pyplot as plt

_,perdus,_=simulation(10,1,0.5,5000,1,40)

temps = sorted(perdus.keys())
paquets = [perdus[t] for t in temps]
temps = [t for t in temps ]


plt.figure(figsize=(10, 5))
plt.plot(temps, paquets)
plt.title("Simulation de l'evolution des paquets perdus")
plt.xlabel("Temps")
plt.ylabel("Paquets perdus")
plt.grid()
plt.show()