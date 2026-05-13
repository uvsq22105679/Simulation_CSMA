from csma import Paquet,Station,simulation
import matplotlib.pyplot as plt
import numpy as np

debit,_,_=simulation(5,10,0.001,5000,1)
temps = sorted(debit.keys())
paquets = [debit[t] for t in temps if t > 10]
temps = [t for t in temps if t > 10]

plt.figure(figsize=(10, 5))
plt.plot(temps, paquets)
plt.title("Simulation d'accès au canal avec collisions")
plt.xlabel("Temps")
plt.ylabel("Paquets transmis")
plt.grid()
plt.show()
