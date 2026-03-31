import pandas as pd


def cv2df(filepath): # Convertit un fichier .tdat BBOB en DataFrame 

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


def load_data(base_path, algo, problem, dimension):
    filepath = f'{base_path}/{algo}/data_f{problem}/bbobexp_f{problem}_DIM{dimension}.tdat'
    df = cv2df(filepath)
    return df

