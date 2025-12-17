# genetic_algorithm.py
import random
from snake import Snake
from neural_network import NeuralNetwork

class GeneticAlgorithm:
    def __init__(self, size=50):
        self.size = size
        self.population = [Snake() for _ in range(size)]
        self.generation = 1
        self.best_fitness = 0
        self.history = []

    def evaluate(self):
        from game import Game
        
        # On simule le jeu pour tous les serpents (sauf celui qui a déjà joué via main.py si c'est le cas)
        # Mais pour être sûr, on vérifie s'ils sont en vie.
        # Le main.py joue population[0].
        # Donc pour les autres, on doit simuler.
        
        for snake in self.population:
            if not snake.alive:
                snake.calculate_fitness()
                continue
                
            # Pour ceux qui n'ont pas joué (alive=True), on lance une simulation sans affichage
            game = Game(snake)
            # Limite de sécurité pour éviter les boucles infinies si le snake tourne en rond indéfiniment sans mourir
            # Mais Snake.move a une limite steps_without_food > 120 -> alive=False
            while snake.alive:
                game.update()
            
            snake.calculate_fitness()
            
        # Tri de la population par fitness décroissante
        self.population.sort(key=lambda s: s.fitness, reverse=True)
        
        # Mise à jour des stats
        self.best_fitness = self.population[0].fitness
        self.history.append(self.best_fitness)
        
        return self.population[0]

    def select(self):
        selected = []
        # On garde les meilleurs (Elitisme est fait dans reproduce, mais ici on sélectionne des parents)
        # Sélection par tournoi
        n_select = self.size
        
        for _ in range(n_select):
            # Tournoi de taille 3
            aspirants = [random.choice(self.population) for _ in range(3)]
            best_aspirant = max(aspirants, key=lambda s: s.fitness)
            selected.append(best_aspirant)
            
        return selected

    def reproduce(self, selected):
        new_population = []
        
        # 1. Elitisme : on garde le meilleur de la génération précédente tel quel
        best_snake = self.population[0]
        # On doit créer une COPIE ou un nouveau serpent avec les mêmes poids
        # Sinon en réinitialisant le snake dans le futur, on risque de perdre l'état ?
        # Snake.reset() remet à zéro les positions mais garde le network.
        # Donc on peut réutiliser une nouvelle instance avec le mêm network.
        elite = Snake(network=best_snake.network)
        new_population.append(elite)
        
        # 2. Reproduction pour le reste
        while len(new_population) < self.size:
            parent1 = random.choice(selected)
            parent2 = random.choice(selected)
            
            # Crossover
            child_net = NeuralNetwork.crossover(parent1.network, parent2.network)
            
            # Mutation
            child_net.mutate(rate=0.1) # Taux de mutation de 10%
            
            new_population.append(Snake(network=child_net))
            
        self.population = new_population
        self.generation += 1

    # ======================================================
    # Partie Question 
    # ======================================================
    """
    
    PARTIE 1 – ALGORITHMES GÉNÉTIQUES
    
    1. REPRÉSENTATION CHROMOSOMIQUE
    ➜ Chromosome = poids du réseau de neurones du Snake

    - Représentation réelle (choisie ici) :
        Chaque gène est un poids réel (float) du réseau neuronal.
        Exemple : [-0.23, 1.4, 0.02, ...]

    - Représentation binaire (alternative théorique) :
        Chaque poids serait encodé sur N bits (ex : 16 bits).
        Longueur = nb_poids * nb_bits

    ➜ Justification :
        - Réelle : espace de recherche continu, convergence plus rapide
        - Binaire : espace discret plus complexe, mutation moins fine

    ➜ Longueur du chromosome :
        = nombre total de poids du NeuralNetwork

            Fitness = combinaison normalisée de :
        - score (pommes mangées)
        - durée de vie
        - efficacité (score / steps)

        ➜ Évite les solutions "tricheuses" :
        - Un serpent qui tourne en rond sans manger
        - Un serpent suicidaire qui mange une pomme rapidement

        Fitness normalisée pour éviter domination d'un critère
            Méthode choisie : SÉLECTION PAR TOURNOI + ÉLITISME

        ➜ Justification :
        - Plus robuste que la roulette
        - Maintient la pression sélective
        - L'élitisme empêche la perte des meilleures solutions
            (b) Croisement :
        - Croisement uniforme sur les poids du réseau

        (c) Mutation :
        - Bruit gaussien ajouté aux poids

        ➜ Effet sur la diversité :
        - Croisement : recombinaison des bonnes solutions
        - Mutation : évite la convergence prématurée
    Problèmes possibles :

    1. Convergence prématurée
       ➜ Solution : augmenter mutation dynamiquement
       ➜ Détection : stagnation de self.history

    2. Sur-apprentissage à une configuration
       ➜ Solution : varier la position des pommes

    3. Fitness mal définie
       ➜ Solution : ajuster pondérations et normalisation

    Métrique de progression :
    - Best fitness par génération
    - Moyenne de fitness
    """