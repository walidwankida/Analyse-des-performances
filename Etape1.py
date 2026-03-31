"""
ÉTAPE 1 : Analyse de Hill Climbing sur UN problème (f1, dimension 10)


Ce script génère :
- Figure 1 : Courbe de convergence d'UN run
- Figure 2 : Courbes de 5 runs superposés
- Figure 3 : Courbe de la moyenne des runs

Auteurs : ZAOUI Anass et WANKIDA Walid

"""

import pandas as pd
import matplotlib.pyplot as plt
from ConverDATA import load_data



BASE_PATH = 'code' # Chemin vers les données Hill Climbing

# Problème à analyser pour l'étape 1
PROBLEM = 1  # f1 = Sphere
DIMENSION = 10
ALGO = 'HILL'




def figure1_un_run(df, problem, dimension): # FIGURE 1 : Courbe de convergence d'un run

    data_run1 = df[df['run_id'] == 1]
    
    plt.figure(figsize=(10, 6))
    
    plt.plot(data_run1['eval'], data_run1['best_fitness'], 
             color='red', label='Best fitness')
    
    plt.xscale('log')
    plt.yscale('log')
    plt.xlabel("Nombre d'évaluations")
    plt.ylabel('Best fitness - Fopt')
    plt.title(f'Convergence de Hill Climbing - Run 1\nFonction f{problem}, Dimension {dimension}')
    plt.legend(fontsize=11)
    plt.grid(True)
    plt.show()
    




def figure2_5_runs(df, problem, dimension):

    plt.figure(figsize=(10, 6))
    
    runs = 5
    colors = ['red', 'purple', 'blue', 'green', 'orange']
    
    fitness_finales = []
    
    for i in range (runs):
        data_run = df[df['run_id'] == i+1]
        color = colors[i]
        
        plt.plot(data_run['eval'], data_run['best_fitness'], color=color,label=f'Run {i}')
        
        fitness_finales.append(data_run['best_fitness'].iloc[-1])
    
    plt.xscale('log')
    plt.yscale('log')
    plt.xlabel("Nombre d'évaluations")
    plt.ylabel('Best fitness - Fopt')
    plt.title(f'Convergence de Hill Climbing - {runs} runs\nFonction f{problem} , Dimension {dimension}')
    plt.legend()
    plt.grid(True)
    plt.show()
    


def figure3_moyenne(df, problem, dimension): # FIGURE 3 : Courbe de la moyenne des runs

    stats = df.groupby('eval')['best_fitness'].agg(['mean', 'std', 'min', 'max'])
    stats= stats.reset_index()
    
    plt.figure(figsize=(10, 6))
    

    plt.plot(stats['eval'], stats['mean'], 
             color='red', linewidth=2.5, label='Moyenne')
    
    plt.fill_between(stats['eval'], stats['min'], stats['max'],
                     color='red', alpha=0.2, label='Min-Max')
    
    plt.xscale('log')
    plt.yscale('log')
    plt.xlabel("Nombre d'évaluations")
    plt.ylabel('Best fitness - Fopt')
    plt.title(f'Convergence moyenne de Hill Climbing\nFonction f{problem} , Dimension {dimension}')
    plt.legend()
    plt.grid(True)
    plt.show()
    

def statistiques_runs(df):
    fitness_finales = df.groupby('run_id')['best_fitness'].last()
    stats = {'eval': df['eval'].max(),
             'mean': fitness_finales.mean(),
             'min': fitness_finales.min(),
             'max': fitness_finales.max(),
             'std': fitness_finales.std()}
    return stats




    
print("ETAPE 1 : Analyse de Hill Climbing sur f1, dimension 10")

df = load_data(BASE_PATH,ALGO,PROBLEM, DIMENSION)
    
figure1_un_run(df, PROBLEM, DIMENSION)
   
figure2_5_runs(df, PROBLEM, DIMENSION)
    
figure3_moyenne(df, PROBLEM, DIMENSION)

stats_run1 = statistiques_runs(df[df['run_id'] == 1])
stats_5runs = statistiques_runs(df)
    
print("Synthese des resultats :")
print(f"Run 1 - Fitness finale : {stats_run1['min']}, Evaluations : {stats_run1['eval']}")
print(f"5 runs - Fitness finale min : {stats_5runs['min']}, max : {stats_5runs['max']}, mean : {stats_5runs['mean']}, std : {stats_5runs['std']}")
    