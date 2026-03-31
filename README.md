Analyse expérimentale et benchmarking d'algorithmes d'optimisation boîte-noire

Étude comparative de Hill Climbing, Algorithme Génétique et Recherche Aléatoire sur le benchmark BBOB

Auteurs : Anass ZAOUI & Walid WANKIDA
Institution : EILCO — Université du Littoral Côte d'Opale, Calais, France

Description
  Ce projet propose une analyse expérimentale rigoureuse de trois algorithmes d'optimisation boîte-noire continue sur le benchmark BBOB (Black-Box Optimization Benchmarking) :
  
  Hill Climbing — recherche locale par descente de gradient
  GA (Algorithme Génétique) — métaheuristique évolutionnaire à population
  RANDOMSEARCH — recherche aléatoire utilisée comme baseline
  
  L'analyse est structurée en trois étapes progressives : étude d'un algorithme sur un seul problème, comparaison multi-problèmes et multi-dimensions, puis comparaison globale des trois algorithmes.

Prérequis:

  Python 3.10+
  pandas
  matplotlib
  numpy

Étape 1 — Analyse de Hill Climbing sur f1, dimension 10

  Génère trois figures :
  
    Courbe de convergence d'un run unique (Run 1)
    Superposition de 5 runs
    Moyenne des runs avec enveloppe min/max

Étape 2 — Impact du type de problème et de la dimension

  Génère un graphique à 3 sous-figures (une par dimension) comparant la fitness finale moyenne de HILL, GA et RANDOMSEARCH sur les fonctions f1, f8, f12, f15 et f24.

Données
  Les données expérimentales proviennent de l'archive officielle BBOB : https://numbbo.github.io/data-archive/bbob/
  Chaque fichier .tdat contient l'historique des évaluations de plusieurs runs.
  Le module ConverDATA.py assure le parsing de ce format et retourne un DataFrame pandas avec les colonnes run_id, eval, fitness et best_fitness.

Fonctions BBOB analysées
  f1 : Séparable (Sphere)
  f8 : Faible conditionnement (Rosenbrock)
  f12 : Fort conditionnement, unimodale
  f15 : Multimodale, structure adéquate (Rastrigin)
  f24 : Multimodale, structure faible (Lunacek)
Dimensions testées : 2, 10, 40

Résultats principaux

  Hill Climbing excelle sur les fonctions séparables et unimodales (fitness ≈ 10⁻⁷), mais se piège systématiquement dans les optima locaux des fonctions multimodales.
  GA est plus robuste sur les fonctions multimodales et résiste mieux à l'augmentation de la dimension.
  RANDOMSEARCH valide l'utilité des deux autres algorithmes en servant de baseline : il est systématiquement surpassé d'un facteur 10² à 10⁶.

Reproductibilité
  L'ensemble du code, des données et des figures est disponible dans ce dépôt. Les résultats sont entièrement reproductibles en exécutant les trois scripts dans l'ordre, avec les données BBOB fournies.

DOI Zenodo : 10.5281/zenodo.19350056
  
