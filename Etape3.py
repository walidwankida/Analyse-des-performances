"""
ÉTAPE 3 : Comparaison des algorithmes - Hill Climbing vs GA vs RANDOMSEARCH

Ce script génère :
- Figure : Comparaison globale avec 3 subplots (un par dimension)
  Style : comme l'image de référence

Auteurs : ZAOUI Anass et WANKIDA Walid

"""

import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

BASE_PATH = 'code'
ALGOS = ['HILL', 'GA', 'RANDOMSEARCH']
ALGO_COLORS = {'HILL': 'red',   'GA': 'green', 'RANDOMSEARCH': 'purple'}
PROBLEMS = [1, 8, 12, 15, 24]
PROBLEM_LABELS = {
    1: 'f1\n(Separable)',
    8: 'f8\n(Low cond.)',
    12: 'f12\n(High cond.)',
    15: 'f15\n(Multimodal)',
    24: 'f24\n(Weak struct.)'
}
DIMENSIONS = [2, 10, 40]


def load_data_algo(base_path, algo, prob, dimension):
    if algo == 'RANDOMSEARCH':
        filepath = f'{base_path}/{algo}/data_f{prob}/bbobexp_f{prob}_DIM{dimension}_i1.tdat'
    else:
        filepath = f'{base_path}/{algo}/data_f{prob}/bbobexp_f{prob}_DIM{dimension}.tdat'
    
    try:
        donnees = []
        run_actuel = 0
        with open(filepath, 'r') as file:
            for ligne in file:
                ligne = ligne.strip()
                if ligne.startswith('%'):
                    if "function evaluation" in ligne:
                        run_actuel += 1
                    continue
                if ligne:
                    valeurs = ligne.split()
                    if len(valeurs) >= 4:
                        donnees.append({
                            'run_id': run_actuel,
                            'eval': int(valeurs[0]),
                            'fitness': float(valeurs[1]),
                            'best_fitness': float(valeurs[2])
                        })
        df = pd.DataFrame(donnees)
        return df
    except FileNotFoundError:
        print(f"Fichier non trouvé : {filepath}")
        return None


def figure_comparaison_3_subplots(base_path, algos, problems, dimensions):
    
    fig, axes = plt.subplots(1, 3, figsize=(18, 6), sharey=True)
    
    n_probs = len(problems)
    n_algos = len(algos)
    bar_width = 0.25
    x = np.arange(n_probs)
    
    for dim_idx, dim in enumerate(dimensions):
        ax = axes[dim_idx]
        
        for algo_idx, algo in enumerate(algos):
            fitness_values = []
            
            for prob in problems:
                df = load_data_algo(base_path, algo, prob, dim)
                if df is not None:
                    fitness_mean = df.groupby('run_id')['best_fitness'].last().mean()
                    fitness_values.append(fitness_mean)
                else:
                    fitness_values.append(np.nan)
            
            offset = (algo_idx - 1) * bar_width
            bars = ax.bar(x + offset, fitness_values, bar_width * 0.9,
                          color=ALGO_COLORS[algo],
                          edgecolor='black',
                          linewidth=0.5,
                          label=algo)
            

            for i, (bar, val) in enumerate(zip(bars, fitness_values)):
                if not np.isnan(val):
                    height = bar.get_height()
                    ax.text(bar.get_x() + bar.get_width()/2, height,
                            f'{val:.1e}',
                            ha='center', va='bottom',
                            fontsize=7, rotation=90)
        
        ax.set_yscale('log')
        ax.set_title(f'Dimension {dim}', fontsize=14, fontweight='bold')
        ax.set_xlabel('Problèmes', fontsize=11)
        ax.set_xticks(x)
        ax.set_xticklabels([PROBLEM_LABELS[p] for p in problems], fontsize=9)
        ax.grid(axis='y', linestyle='--', alpha=0.5)
        
        if dim_idx == 0:
            ax.set_ylabel('Fitness moyenne finale (log)', fontsize=11)
        
        if dim_idx == 2:
            ax.legend(loc='upper right', fontsize=10)
    
    fig.suptitle('Comparaison des algorithmes : HILL vs GA vs RANDOMSEARCH\nFitness finale moyenne par problème et dimension')
    plt.show()



print("ETAPE 3 : Comparaison des algorithmes - HILL vs GA vs RANDOMSEARCH")


figure_comparaison_3_subplots(BASE_PATH, ALGOS, PROBLEMS, DIMENSIONS)
