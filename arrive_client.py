from csma import Paquet,Station,simulation
import matplotlib.pyplot as plt

_,_,arrive=simulation(5,10,0.1,5000,1,40)
temps = sorted(arrive.keys())
paquets = [arrive[t] for t in temps ]
temps = [t for t in temps ]


plt.figure(figsize=(10, 5))
plt.plot(temps, paquets)
plt.title("Simulation de l'arrivée des paquets")
plt.xlabel("Temps")
plt.ylabel("Paquets dans buffer")
# plt.ylim(8,10)
plt.grid()
plt.show()