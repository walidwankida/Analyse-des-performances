
"""
ÉTAPE 2 : Comparaison des problèmes et dimensions - Hill Climbing


Ce script génère :
- Figures 1 : Comparaison des moyennes des best fitness par dimension pour les problèmes f1, f8, f12, f15 et f24
- Figures 2 : Distribution des fitness finales par dimension pour les problèmes f1, f8, f12, f15 et f24


Auteurs : ZAOUI Anass et WANKIDA Walid

"""

import matplotlib.pyplot as plt
from ConverDATA import load_data

BASE_PATH = 'code'
ALGO = 'HILL'
PROBLEMS = [1,8,12,15,24]  
DIMENSIONS = [2, 10, 40]
DIM_ANALYSE = 10



def figures_comparaison_problemes_dimensions(base_path, algo, problems, dimensions):
    for prob in problems:
        plt.figure(figsize=(10, 6))
        plt.yscale('log')
        plt.xscale('log')
        for dimension in dimensions:
            df = load_data(base_path, algo, prob, dimension)
            if df is not None:
                moy_fitness = df.groupby('eval')['best_fitness'].mean()
                plt.plot(moy_fitness.index, moy_fitness, label=f'Dim {dimension}')
                plt.xlabel('eval')
                plt.ylabel('Moy best fitness')
        plt.title(f'Comparaison des moyennes des best fitness par dimension - Hill Climbing (f{prob})')
        plt.legend()
        plt.grid()
        plt.legend()
        plt.show()
    
def figure_boxplot_dimensions(base_path, algo, problems, dimensions):
    plt.figure(figsize=(10, 6))
    i=0
    for prob in problems:
        plt.subplot(1, 5, i+1)
        data_boxplot = []
        labels = []
        for dimension in dimensions:
            df = load_data(base_path, algo , prob, dimension)
            if df is not None:
                fitness_finales = df.groupby('run_id')['best_fitness'].last().tolist()
                data_boxplot.append(fitness_finales)
                labels.append(f'Dim {dimension}')
                plt.boxplot(data_boxplot, labels=labels, patch_artist=True)
                plt.yscale('log') 
                plt.ylabel('Fitness finale')
                plt.title(f'Hill Climbing (f{prob})')
                plt.grid()
        plt.xlabel('Dimension')
        i+=1
    plt.suptitle('Comparaison des distributions des fitness finales par dimension pour les problèmes f1, f8, f12, f15 et f24')
    plt.show()
    
 
   
print("ETAPE 2 : Comparaison des problemes et dimensions - Hill Climbing")
    
figures_comparaison_problemes_dimensions(BASE_PATH, ALGO, PROBLEMS, DIMENSIONS)
figure_boxplot_dimensions(BASE_PATH, ALGO, PROBLEMS, DIMENSIONS)
    

        
            
            

            
