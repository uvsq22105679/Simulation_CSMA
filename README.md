# Simulation CSMA - Exponential Backoff

## Description

Ce projet simule un protocole CSMA basé sur l'algorithme **Exponential Backoff**. Il modélise N stations qui partagent un canal de communication et gèrent les collisions via un backoff exponentiel.

---

## Structure du projet

```
.
├── csma.py              # Fichier principal : contient le simulateur
├── debit.py             # Trace l'évolution du débit n(t)/t au cours du temps
├── arrive_client.py     # Trace l'évolution du nombre de paquets dans les buffers
├── paquets_perdus.py    # Trace l'évolution du taux de paquets perdus
├── variation_lambda.py  # Trace le débit en fonction de λ
├── variation_n.py       # Trace le débit en fonction de N
├── maximisation.py      # Détermine le N optimal avec un intervalle de confiance à 95%
└── README.md
```

---

## Fichier principal : csma.py

Contient trois classes et une fonction principale :

### `Evenement`
Représente un événement dans l'échéancier.
- `date` : instant auquel l'événement se produit
- `type` : `"arrivee"` ou `"pret"`
- `station` : la station concernée

### `Station`
Modélise une station du réseau.
- `K` : capacité maximale du buffer
- `lambdaa` : taux d'arrivée des paquets
- `to` : paramètre de base du backoff (τ)
- `buffer` : file d'attente des paquets
- `etat` : état courant pour le calcul du backoff

### `Paquet`
Représente un paquet à transmettre.

### `simulation(N, K, L, T_max, to=1, seed=None)`
Fonction principale de simulation.

Retourne trois dictionnaires `{t -> valeur}` :
- `dico_debit` : débit cumulé n(t)/t
- `dico_perte` : taux de paquets perdus
- `dico_buffer` : nombre moyen de paquets en attente par station

---

## Utilisation

### Lancer la simulation de base
```bash
python csma.py
```

### Tracer le débit au cours du temps
```bash
python debit.py
```

### Tracer l'évolution du buffer
```bash
python arrive_client.py
```

### Tracer le taux de paquets perdus
```bash
python paquets_perdus.py
```

### Tracer le débit en fonction de λ
```bash
python variation_lambda.py
```

### Tracer le débit en fonction de N
```bash
python variation_n.py
```

### Trouver le N optimal (IC à 95%)
```bash
python maximisation.py
```

---

## Dépendances

```bash
pip install matplotlib numpy
```

---

## Principes de fonctionnement

Le simulateur repose sur un **échéancier à événements discrets** (liste triée par date). Le temps avance d'un événement au suivant sans parcourir les instants intermédiaires.

Deux types d'événements sont gérés :

- **`arrivee`** : un paquet arrive dans la file d'une station. Le prochain paquet est immédiatement programmé selon une loi exponentielle de paramètre λ.

- **`pret`** : une station tente d'émettre. Si le canal est occupé, l'émission est reportée. Si le canal est libre, on vérifie si d'autres stations veulent émettre dans le même créneau [T, T+1]. S'il y a collision, toutes les stations concernées tirent un nouveau backoff exponentiel. Sinon, l'émission réussit.