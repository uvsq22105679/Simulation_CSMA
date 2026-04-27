from csma import Paquet,Station,main
import matplotlib.pyplot as plt

debit,_,_=main(10,10,0.5,5000,1,40)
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
