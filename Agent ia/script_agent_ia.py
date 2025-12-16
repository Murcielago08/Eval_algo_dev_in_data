import random


class Agent:
    """
    Classe de base pour un Agent IA générique.
    """
    def __init__(self, actions):
        """
        Initialise l'agent.
        :param actions: Liste des actions possibles que l'agent peut effectuer.
        """
        self.actions = actions

    def choose_action(self, state):
        """
        Choisit une action à effectuer dans un état donné.
        Doit être implémenté par les sous-classes.
        """
        raise NotImplementedError("La méthode choose_action doit être implémentée.")

    def learn(self, state, action, reward, next_state):
        """
        Met à jour la stratégie de l'agent (si applicable).
        """
        pass

class QLearningAgent(Agent):
    """
    Agent utilisant l'algorithme Q-Learning pour apprendre une politique optimale.
    C'est un exemple d'Agent Apprenant (Learning Agent).
    """
    def __init__(self, actions, learning_rate=0.1, discount_factor=0.9, epsilon=0.1):
        """
        :param actions: Liste des actions possibles.
        :param learning_rate: Taux d'apprentissage (alpha).
        :param discount_factor: Facteur d'actualisation (gamma).
        :param epsilon: Probabilité d'exploration (epsilon-greedy).
        """
        super().__init__(actions)
        self.lr = learning_rate
        self.gamma = discount_factor
        self.epsilon = epsilon
        # Table Q : Dictionnaire mappant (état, action) -> valeur Q
        # On initialise paresseusement (lazy initialization)
        self.q_table = {}

    def get_q_value(self, state, action):
        """
        Récupère la valeur Q pour une paire (état, action).
        Retourne 0.0 si la paire n'a pas encore été visitée.
        """
        return self.q_table.get((state, action), 0.0)

    def choose_action(self, state):
        """
        Choisit une action via la stratégie Epsilon-Greedy.
        """
        # Exploration
        if random.random() < self.epsilon:
            return random.choice(self.actions)
        
        # Exploitation : choisir l'action avec la meilleure Q-value
        q_values = [self.get_q_value(state, a) for a in self.actions]
        max_q = max(q_values)
        
        # En cas d'égalité, on choisit aléatoirement parmi les meilleures actions
        best_actions = [a for a, q in zip(self.actions, q_values) if q == max_q]
        return random.choice(best_actions)

    def learn(self, state, action, reward, next_state):
        """
        Met à jour la Q-Table selon l'équation de Bellman pour Q-Learning :
        Q(s,a) <- Q(s,a) + alpha * [reward + gamma * max(Q(s', a')) - Q(s,a)]
        """
        current_q = self.get_q_value(state, action)
        
        # Calculer max Q pour le prochain état
        next_q_values = [self.get_q_value(next_state, a) for a in self.actions]
        max_next_q = max(next_q_values) if next_q_values else 0.0
        
        # Mise à jour
        new_q = current_q + self.lr * (reward + self.gamma * max_next_q - current_q)
        self.q_table[(state, action)] = new_q

# Exemple d'utilisation simple
if __name__ == "__main__":
    # Définition d'un environnement simpliste (Grid 1D - 5 états)
    # actions: 0=gauche, 1=droite
    actions_possibles = ["gauche", "droite"]
    agent_ia = QLearningAgent(actions_possibles, epsilon=0.1)

    print("--- Démarrage de l'apprentissage ---")
    
    # Simulation de quelques épisodes
    for episode in range(10):
        etat_courant = 0 # État de départ
        steps = 0
        while etat_courant != 4 and steps < 10: # 4 est l'état objectif
            action = agent_ia.choose_action(etat_courant)
            
            # Simulation de l'environnement
            if action == "droite":
                next_etat = min(4, etat_courant + 1)
            else:
                next_etat = max(0, etat_courant - 1)
            
            # Récompense
            recompense = 10 if next_etat == 4 else -1
            
            # Apprentissage
            agent_ia.learn(etat_courant, action, recompense, next_etat)
            
            etat_courant = next_etat
            steps += 1
            
    print("--- Fin de l'apprentissage ---")
    print("Aperçu de la Q-Table apprendue :")
    for k, v in list(agent_ia.q_table.items())[:5]:
        print(f"État: {k[0]}, Action: {k[1]} -> Q-Value: {v:.2f}")
