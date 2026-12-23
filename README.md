#  SOC Monitor — Outil de surveillance et de détection de sécurité

**SOC Monitor** est un projet personnel développé en Python permettant de collecter, analyser et surveiller des événements de sécurité provenant de plusieurs fichiers de logs.

Inspiré du fonctionnement des solutions SIEM (*Security Information and Event Management*), cet outil permet de détecter certains comportements suspects liés aux authentifications, de générer des alertes de sécurité et de produire des rapports d'analyse.

Ce projet a été réalisé dans le cadre de mon apprentissage pratique en cybersécurité et en développement Python.

---

## 1. Objectifs du projet

- Collecter des événements provenant de plusieurs fichiers de logs.
- Analyser et structurer les données d'authentification.
- Enregistrer les événements dans une base de données SQLite.
- Détecter des comportements suspects à l'aide de règles prédéfinies.
- Générer des alertes avec différents niveaux de sévérité.
- Produire des statistiques sur les événements collectés.
- Exporter les résultats dans des rapports JSON et CSV.
- Visualiser les statistiques à l'aide de graphiques.

## 2. Technologies utilisées

| Technologie | Utilisation |
|---|---|
| Python 3.12 | Langage de programmation principal |
| SQLite | Stockage des événements |
| Matplotlib | Visualisation des statistiques |
| Pytest | Tests automatisés |
| JSON | Exportation des rapports |
| CSV | Exportation des événements |
| Git / GitHub | Gestion de versions et hébergement du projet |

## 3. Architecture et fonctionnalités

Le projet est organisé en plusieurs modules indépendants afin de faciliter la maintenance et l'évolution du code.

### 3.1 Collecte des logs (Collector)

Le module Collector récupère les événements à partir de plusieurs fichiers de logs :

- `auth.log`
- `windows_events.log`

### 3.2 Analyse des événements (Parser)

Le module Parser transforme les lignes brutes en données structurées comprenant :

- Timestamp : date et heure de l'événement.
- IP Address : adresse IP.
- Username : nom d'utilisateur.
- Status : résultat de la tentative de connexion.

### 3.3 Stockage des données (Database)

Les événements analysés sont enregistrés dans une base de données SQLite.

La table `events` contient les informations relatives aux événements collectés.

Un index unique permet d'éviter l'enregistrement de doublons.

### 3.4 Moteur de détection (Detection Engine)

Le moteur de détection applique deux règles principales :

**Règle 1 : Tentatives de connexion échouées répétées**

Détecte au moins trois tentatives de connexion échouées provenant d'une même adresse IP.

Sévérité : HIGH.

**Règle 2 : Connexion réussie après plusieurs échecs**

Détecte une connexion réussie après au moins deux tentatives de connexion échouées provenant d'une même adresse IP.

Sévérité : MEDIUM.

### 3.5 Gestion des alertes (Alert Manager)

Le module Alert Manager centralise les alertes générées par le moteur de détection et affiche les informations importantes :

- Adresse IP concernée.
- Niveau de sévérité.
- Nombre de tentatives échouées.
- Description de l'événement détecté.

### 3.6 Statistiques (Statistics)

Le module Statistics calcule :

- Le nombre total d'événements.
- Le nombre de connexions réussies.
- Le nombre de connexions échouées.
- Le nombre d'adresses IP uniques.

### 3.7 Génération des rapports (Report Generator)

Le module Report Generator produit deux formats de rapports :

- **JSON** : contient les événements et les alertes de sécurité.
- **CSV** : permet d'exploiter les événements dans un format tabulaire.

### 3.8 Visualisation des données (Visualization)

Le module Visualization utilise Matplotlib pour générer un graphique représentant le nombre de connexions réussies et échouées.

Le graphique est enregistré au format PNG dans le dossier `reports`.

---

## 4. Captures d'écran du projet

Cette section présente les principales fonctionnalités de SOC Monitor à travers des captures d'écran réalisées pendant le développement et les tests.

### 4.1 Collecte et analyse des événements

Affichage des événements collectés à partir des fichiers de logs et convertis en données structurées.

![Collecte des événements](screenshots/01-collecte-evenements.png)

### 4.2 Stockage des événements dans SQLite

Visualisation des événements enregistrés dans la base de données SQLite, à travers la table `events`.

![Base de données SQLite](screenshots/02-base-donnees.png)

### 4.3 Détection et gestion des alertes

Présentation des alertes générées par le moteur de détection, avec les niveaux de sévérité HIGH et MEDIUM.

![Détection et alertes de sécurité](screenshots/03-alertes-securite.png)

### 4.4 Visualisation des statistiques

Graphique généré avec Matplotlib présentant les connexions réussies et échouées.

![Statistiques des connexions](screenshots/04-statistiques.png)

### 4.5 Tests automatisés

Exécution des tests unitaires avec Pytest.

Les cinq tests réalisés sur les modules Parser, Detection Engine et Statistics ont réussi.

![Résultats des tests automatisés](screenshots/05-tests-automatises.png)

---

## 5. Structure du projet

```text
SOC-Monitor/
│
├── data/
│   ├── auth.log
│   └── windows_events.log
│
├── database/
│
├── reports/
│   ├── soc_report.json
│   ├── soc_events.csv
│   └── login_statistics.png
│
├── screenshots/
│   ├── 01-collecte-evenements.png
│   ├── 02-base-donnees.png
│   ├── 03-alertes-securite.png
│   ├── 04-statistiques.png
│   └── 05-tests-automatises.png
│
├── src/
│   ├── main.py
│   ├── collector.py
│   ├── parser.py
│   ├── database.py
│   ├── detection_engine.py
│   ├── alert_manager.py
│   ├── soc_statistics.py
│   ├── report_generator.py
│   └── visualization.py
│
├── tests/
│   ├── test_parser.py
│   ├── test_detection_engine.py
│   └── test_statistics.py
│
├── .gitignore
├── README.md
└── requirements.txt
```

---

## 6. Installation et configuration

### Prérequis

- Python 3.12 ou une version compatible.
- Git.
- Ubuntu ou un environnement Linux.

### Étape 1 — Cloner le dépôt

```bash
git clone [URL_DU_DEPOT_GITHUB]
cd SOC-Monitor
```

### Étape 2 — Créer un environnement virtuel

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Étape 3 — Installer les dépendances

```bash
python -m pip install -r requirements.txt
```

### Étape 4 — Exécuter l'application

Depuis la racine du projet :

```bash
python src/main.py
```

Le programme collecte les événements, les analyse, les enregistre dans SQLite, applique les règles de détection et génère les rapports et graphiques.

---

## 7. Tests automatisés

Les tests sont réalisés avec Pytest.

Pour exécuter tous les tests :

```bash
python -m pytest -v
```

### Résultats obtenus

| Module testé | Nombre de tests | Résultat |
|---|---:|---|
| Parser | 2 | Réussis |
| Detection Engine | 2 | Réussis |
| Statistics | 1 | Réussi |
| **Total** | **5** | **5 réussis** |

Ces tests permettent de vérifier le fonctionnement des principales règles de traitement et de détection.

---

## 8. Exemples de résultats

Le jeu de données utilisé pour les essais contient neuf événements d'authentification.

Les résultats obtenus lors de l'exécution comprennent :

- 9 événements collectés.
- 1 alerte HIGH pour des tentatives de connexion échouées répétées.
- 1 alerte MEDIUM pour une connexion réussie après plusieurs échecs.
- 2 rapports générés : JSON et CSV.
- 1 graphique de statistiques généré.

Ces résultats correspondent au jeu de données simulé fourni avec le projet.

---

## 9. Améliorations futures

Plusieurs évolutions pourraient être apportées au projet :

- Ajouter de nouvelles règles de détection.
- Prendre en charge davantage de formats de logs.
- Ajouter des tests d'intégration.
- Développer une interface graphique de surveillance.
- Améliorer la visualisation des alertes.
- Ajouter des fonctionnalités de filtrage et de recherche des événements.

---

## 10. Conclusion

SOC Monitor m'a permis de mettre en pratique plusieurs concepts liés à la cybersécurité et au développement logiciel.

À travers ce projet, j'ai travaillé sur la collecte et l'analyse de logs, le stockage des événements, la détection de comportements suspects, la gestion des alertes, la génération de rapports et les tests automatisés.

Ce projet constitue une étape dans mon apprentissage de la cybersécurité et des outils de surveillance utilisés dans les environnements SOC.

---

**Projet personnel réalisé dans un objectif d'apprentissage et d'expérimentation en cybersécurité.**
