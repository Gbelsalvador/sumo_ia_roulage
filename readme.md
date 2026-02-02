
# 🚦 Carrefour Routier avec Contrôle Adaptatif (SUMO + TraCI)

Simulation d'un carrefour à 4 branches avec contrôle de feux de circulation adaptatif utilisant SUMO et l'API TraCI ( Traffic Control Interface).

## 📁 Structure du Projet

```
├── carrefour.nod.xml   # Définition des nœuds (intersections)
├── carrefour.edg.xml   # Définition des arêtes (routes)
├── carrefour.net.xml   # Réseau généré (netconvert)
├── traffic.rou.xml     # Routes et flux de véhicules
├── control.py          # Contrôleur adaptatif Python (TraCI)
└── config.sumocfg      # Fichier de configuration (à créer)
```

## 🗺️ Description du Réseau

- **Carrefour central** (`c`) : Intersection à feux de circulation (100, 100)
- **4 entrées** : Nord (`n`), Sud (`s`), Est (`e`), Ouest (`w`)
- **Routes** :
  - **NS** : Nord → Sud (straight)
  - **WE** : Ouest → Est (straight)
- **Véhicules** : 4 véhicules initiaux (alternance NS/WE)

## 🧠 Algorithme de Contrôle Adaptatif

Le script `control.py` implémente une logique simple d'optimisation :

```python
Si (véhicules sur NS) > (véhicules sur WE) :
    → Feu Vert pour NS (Phase 0)
Sinon :
    → Feu Vert pour WE (Phase 2)
```

**Phases du feu** :
- Phase 0 : NS = Vert, WE = Rouge (`GGrr`) - 42s max
- Phase 1 : NS = Jaune, WE = Rouge (`yyrr`) - 3s
- Phase 2 : NS = Rouge, WE = Vert (`rrGG`) - 42s max  
- Phase 3 : NS = Rouge, WE = Jaune (`rryy`) - 3s

## 🚀 Prérequis

- [SUMO](https://www.eclipse.org/sumo/) ≥ 1.15.0 (installé et dans le PATH)
- Python ≥ 3.7
- Module `traci` (installé avec SUMO ou via `pip install traci`)

## 🎮 Lancement de la Simulation

### 1. Créer le fichier de configuration (`config.sumocfg`)

```xml
<?xml version="1.0" encoding="UTF-8"?>
<configuration>
    <input>
        <net-file value="carrefour.net.xml"/>
        <route-files value="traffic.rou.xml"/>
    </input>
    <time>
        <begin value="0"/>
        <end value="1000"/>
    </time>
</configuration>
```

### 2. Lancer le contrôleur adaptatif

```bash
python control.py
```

La simulation s'ouvrira dans SUMO-GUI avec :
- Démarrage automatique (`--start`)
- Contrôle en temps réel via TraCI
- Mise à jour toutes les 0.3s des phases de feux

## 🔧 Personnalisation

### Modifier le trafic
Dans `traffic.rou.xml`, ajouter des véhicules :
```xml
<vehicle id="v5" type="car" route="NS" depart="5"/>
```

### Ajuster le contrôle
Dans `control.py`, modifier la logique :
```python
# Exemple : Seuil minimum avant changement
if ns > we + 2:  # Tolérance de 2 véhicules
    traci.trafficlight.setPhase("c", 0)
```

## 📊 Métriques Observables

- Nombre de véhicules par approche (`traci.edge.getLastStepVehicleNumber`)
- Temps d'attente moyen
- Débit du carrefour

## 📝 Notes

- Le réseau a été généré avec `netconvert` à partir des fichiers nod/edg
- Les coordonnées sont décalées (+100, +100) dans le `net.xml`
- Les vitesses sont limitées à 13 m/s (~47 km/h)
```