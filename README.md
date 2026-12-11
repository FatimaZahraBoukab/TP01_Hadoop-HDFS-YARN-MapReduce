# TP 01 : Hadoop (HDFS, YARN, MapReduce)

Analyse distribuée des transactions commerciales d'une entreprise marocaine avec **Hadoop 3.3.6** et **Hadoop Streaming** (Python 3).

> Module **Big Data & Clusters Distribués** (Pr. Hassan ZILI), Master Security IT & Big Data (SITBD), FST Tanger, Université Abdelmalek Essaâdi.

## Objectif

Stocker des données de ventes dans **HDFS**, observer la gestion des ressources par **YARN**, puis calculer des indicateurs par ville avec des programmes **MapReduce** écrits en Python : chiffre d'affaires, nombre de transactions, montant maximal, minimal et moyen, chiffre d'affaires global et meilleure ville.

## Contenu du dépôt

| Fichier | Rôle |
|---|---|
| `ventes.txt` | Jeu de données : une ville et un montant (MAD) par ligne |
| `mapper.py` | Mapper : produit les paires (ville, montant) |
| `reducer.py` | Reducer : chiffre d'affaires total par ville |
| `reducer_stat.py` | Reducer paramétrable : `count`, `max`, `min`, `avg`, `sum` |
| `mapper_global.py` | Mapper à clé unique `TOTAL` (chiffre d'affaires global) |
| `reducer_top.py` | Reducer : ville ayant le chiffre d'affaires le plus élevé |

## Données

Neuf transactions, au format `Ville Montant` :

```text
Tanger 1200
Casablanca 2500
Rabat 800
Tanger 1500
Casablanca 1000
Rabat 700
Tanger 300
Marrakech 2000
Marrakech 500
```

## Prérequis

- Hadoop 3.3.6 installé et configuré (mode pseudo-distribué)
- Java 11, Python 3
- HDFS et YARN démarrés : `start-dfs.sh`, `start-yarn.sh`, puis `jps` doit afficher NameNode, DataNode, ResourceManager et NodeManager

## Utilisation

### 1. Tester les scripts en local

Les pipes Linux simulent les phases Map, Shuffle/Sort et Reduce :

```bash
cat ventes.txt | python3 mapper.py | sort | python3 reducer.py
```

### 2. Charger les données dans HDFS

```bash
hdfs dfs -mkdir -p /tp/ventes/input /tp/ventes/backup /tp/ventes/results
hdfs dfs -put ventes.txt /tp/ventes/input/
```

### 3. Lancer un traitement avec Hadoop Streaming

Le répertoire de sortie ne doit pas exister avant l'exécution.

```bash
STREAM=$HADOOP_HOME/share/hadoop/tools/lib/hadoop-streaming-3.3.6.jar

hadoop jar $STREAM \
  -files mapper.py,reducer.py \
  -mapper "python3 mapper.py" -reducer "python3 reducer.py" \
  -input /tp/ventes/input/ventes.txt \
  -output /tp/ventes/results/ca_total

hdfs dfs -cat /tp/ventes/results/ca_total/part-00000
```

Pour relancer un job, supprimer d'abord son dossier de sortie : `hdfs dfs -rm -r /tp/ventes/results/ca_total`

## Traitements disponibles

| Traitement | Mapper | Reducer | Dossier de sortie |
|---|---|---|---|
| Chiffre d'affaires par ville | `mapper.py` | `reducer.py` | `ca_total` |
| Nombre de transactions | `mapper.py` | `reducer_stat.py count` | `nb_transactions` |
| Montant maximal | `mapper.py` | `reducer_stat.py max` | `montant_max` |
| Montant minimal | `mapper.py` | `reducer_stat.py min` | `montant_min` |
| Montant moyen | `mapper.py` | `reducer_stat.py avg` | `montant_moyen` |
| Chiffre d'affaires global | `mapper_global.py` | `reducer_stat.py sum` | `ca_global` |
| Meilleure ville | `mapper.py` | `reducer_top.py` | `ville_top` |

Exemple pour le montant maximal par ville :

```bash
hadoop jar $STREAM \
  -files mapper.py,reducer_stat.py \
  -mapper "python3 mapper.py" -reducer "python3 reducer_stat.py max" \
  -input /tp/ventes/input/ventes.txt \
  -output /tp/ventes/results/montant_max
```

## Résultats

| Traitement | Résultat |
|---|---|
| Chiffre d'affaires par ville | Casablanca 3500, Marrakech 2500, Rabat 1500, Tanger 3000 |
| Nombre de transactions | Casablanca 2, Marrakech 2, Rabat 2, Tanger 3 |
| Montant maximal | Casablanca 2500, Marrakech 2000, Rabat 800, Tanger 1500 |
| Montant minimal | Casablanca 1000, Marrakech 500, Rabat 700, Tanger 300 |
| Montant moyen | Casablanca 1750, Marrakech 1250, Rabat 750, Tanger 1000 |
| Chiffre d'affaires global | 10 500 MAD |
| Meilleure ville | Casablanca (3500 MAD) |

## Supervision

Interfaces Web utilisées pendant le TP :

- NameNode : http://localhost:9870
- ResourceManager : http://localhost:8088
- JobHistory : http://localhost:19888

## Auteure

**Fatima Zahra BOUKAB**, Master SITBD, FST Tanger.
