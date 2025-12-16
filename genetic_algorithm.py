# genetic_algorithm.py
import random
from snake import Snake
from neural_network import NeuralNetwork

class GeneticAlgorithm:


    def __init__(self, size=50, mutation_rate=0.05, crossover_rate=0.8, elite_ratio=0.1):


        self.size = size
        self.population = [Snake() for _ in range(size)]
        self.generation = 1
        self.best_fitness = 0
        self.history = []

        self.mutation_rate = mutation_rate
        self.crossover_rate = crossover_rate
        self.elite_ratio = elite_ratio

    def evaluate(self):


        for snake in self.population:
            score = snake.score
            steps = snake.steps
            alive_time = snake.alive_time

            # Normalisation
            score_norm = score / 10
            time_norm = alive_time / 500
            efficiency = score / max(1, steps)

            # Fitness finale pondérée
            snake.fitness = (
                0.6 * score_norm +
                0.3 * time_norm +
                0.1 * efficiency
            )

            if snake.fitness > self.best_fitness:
                self.best_fitness = snake.fitness

        self.history.append(self.best_fitness)

        return True

    def select(self):

        selected = []

        # Élites
        elite_count = int(self.elite_ratio * self.size)
        elites = sorted(self.population, key=lambda s: s.fitness, reverse=True)[:elite_count]
        selected.extend(elites)

        # Tournois
        while len(selected) < self.size:
            tournament = random.sample(self.population, 3)
            winner = max(tournament, key=lambda s: s.fitness)
            selected.append(winner)

        return selected

    def reproduce(self, selected):


        new_population = []

        elite_count = int(self.elite_ratio * self.size)
        new_population.extend(selected[:elite_count])

        while len(new_population) < self.size:
            parent1, parent2 = random.sample(selected, 2)

            child = Snake()
            child_weights = []

            for w1, w2 in zip(parent1.brain.get_weights(), parent2.brain.get_weights()):
                # Croisement
                if random.random() < self.crossover_rate:
                    gene = w1
                else:
                    gene = w2

                # Mutation
                if random.random() < self.mutation_rate:
                    gene += random.gauss(0, 0.1)

                child_weights.append(gene)

            child.brain.set_weights(child_weights)
            new_population.append(child)

        return new_population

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