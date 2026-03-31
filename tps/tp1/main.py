from random import randint
from timeit import repeat

# Outils =====================================================================


def run_sorting_algorithm(algorithm: str, arr: list[int]) -> None:
    """
    Exécute et mesure le temps d'exécution d'un algorithme de tri.
    
    Args:
        algorithm (str): Le nom de la fonction d'algorithme de tri à tester
        arr (list[int]): La liste d'entiers à trier
        
    Returns:
        None: Affiche le résultat dans la console
    """
    setup_code = f"from __main__ import {algorithm}"
    stmt = f"{algorithm}({arr})"

    times = repeat(setup=setup_code, stmt=stmt, repeat=3, number=10)
    print(f"Algorithme: {algorithm}. Durée d'exécution minimale: {min(times)}")


def randList(n: int, lim: int) -> list[int]:
    """
    Génère une liste d'entiers aléatoires pour les tests de tri.
    
    Crée une liste de taille n contenant des entiers aléatoires
    dans l'intervalle donné.
    
    Args:
        n (int): La taille de la liste à générer
        lim (int): La limite supérieure pour les valeurs aléatoires
        
    Returns:
        list[int]: Une liste de n entiers aléatoires entre 0 et lim-1
    """

    # Initialiser une liste de taille n
    res = [0] * n

    # On remplie chaque element de la liste avec un entier aléatoire
    for i in range(n - 1):
        res[i] = randint(0, lim - 1)

    return res


# Algorithmes ===============================================================


def pythonSort(arr: list[int]) -> None:
    """
    Trie une liste en utilisant l'algorithme de tri intégré de Python.
    
    Args:
        arr (list[int]): La liste d'entiers à trier
        
    Returns:
        None: La liste est triée en place
    """
    arr.sort()


# Main ======================================================================

if __name__ == "__main__":
    n = lim = 1000
    arr = randList(n, lim)

    run_sorting_algorithm(algorithm="pythonSort", arr=arr)
