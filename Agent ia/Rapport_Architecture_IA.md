# Partie 2 : Architecture de l’agent IA (Rapport)

## 1. Choix de l’architecture

**Choix : Agent Apprenant (Q-Learning / Reinforcement Learning)**

J'ai choisi l'architecture de l'**Agent Apprenant**, et plus spécifiquement l’approche par renforcement (Q-Learning), pour les raisons suivantes :

1.  **Adaptabilité :** Contrairement à un simple agent réactif qui suit des règles fixes ("si mur, tourne à gauche"), un agent apprenant peut s'adapter à la topologie de l'environnement sans qu'on ait besoin de programmer explicitement toutes les règles de déplacement.
2.  **Optimisation :** L'agent cherche à maximiser une récompense cumulée à long terme, ce qui lui permet de trouver le chemin le plus court ou le plus sûr pour atteindre un but, surpassant souvent les stratégies gloutonnes (greedy) ou aléatoires.
3.  **Complexité gérable :** Pour un environnement de type "labyrinthe" ou "grille" (comme souvent utilisé avec les algorithmes génétiques), le Q-Learning tabulaire est une solution robuste et facile à implémenter qui illustre parfaitement les concepts d'IA sans nécessiter de réseaux de neurones profonds complexes (DQN).

Les composants principaux de cette architecture sont :
*   **Capteurs :** Pour percevoir l'état actuel (position (x, y), présence de murs).
*   **Actionneurs :** Pour effectuer des mouvements (Haut, Bas, Gauche, Droite).
*   **Élément d'apprentissage :** La Q-Table qui mémorise la qualité de chaque action dans chaque état.
*   **Critique (Reward System) :** Le retour de l'environnement (+100 pour le but, -1 par pas, -10 pour un piège) qui guide l'apprentissage.

---

## 2. Problématique d’apprentissage

**Problématique : Équilibrage Exploration vs Exploitation dans un environnement à récompenses clairsemées (Sparse Rewards).**

*Contexte :* L'agent doit apprendre à naviguer dans une grille de taille N x N contenant des obstacles et un seul but final.

**Pourquoi est-ce une problématique intéressante ?**
Le défi principal réside dans le dilemme **Exploration vs Exploitation**.
*   Si l'agent **exploite** trop tôt (suit uniquement ce qu'il pense être bon), il risque de rester coincé dans une boucle ou un optimum local (ex: tourner en rond près du départ pour éviter des murs, sans jamais trouver la sortie).
*   S'il **explore** trop (mouvements aléatoires), l'apprentissage sera extrêmement lent et il mettra du temps à converger vers une solution efficace.

Dans un environnement où le but est éloigné ("récompense clairsemée"), l'agent reçoit peu de feedbacks positifs au début. Il doit donc être capable d'explorer suffisamment l'environnement pour "découvrir" le but par hasard une première fois, avant de pouvoir consolider sa connaissance (exploitation) pour optimiser le chemin. C'est un défi classique mais fondamental en apprentissage par renforcement.

---

## 3. Intégration avec l’algorithme génétique

Combiner un Agent Apprenant (Q-Learning) avec un Algorithme Génétique (AG) permet de créer une approche hybride puissante, souvent appelée **Evolutionary Reinforcement Learning** ou optimisation d'hyperparamètres.

**Aspects optimisés génétiquement :**
Plutôt que d'apprendre la politique action par action (rôle du Q-learning), l'algorithme génétique peut optimiser les **hyperparamètres** ou la **structure de récompense** de l'agent :
1.  **Taux d'apprentissage ($\alpha$)** : À quelle vitesse l'agent apprend.
2.  **Facteur d'actualisation ($\gamma$)** : Importance du futur vs immédiat.
3.  **Paramètres d'exploration ($\epsilon$ decay)** : Comment la curiosité de l'agent diminue avec le temps.
4.  *(Avancé)* **Forme de la récompense (Reward Shaping)** : L'AG peut faire évoluer les valeurs de récompense (ex: pénalité pour les murs) pour trouver celles qui facilitent le plus l'apprentissage pour l'agent.

**Schéma d’interaction :**

1.  **Population :** L'AG gère une population de "Cerveaux" (chaque individu est un ensemble d'hyperparamètres $[\alpha, \gamma, \epsilon]$).
2.  **Évaluation (Fitness) :**
    *   Pour chaque individu (jeu de paramètres), on instancie un nouvel `QLearningAgent`.
    *   On lance cet agent dans l'environnement pendant $N$ épisodes.
    *   La **Fitness** de l'individu est le score moyen (ou la vitesse de convergence) obtenu par l'agent à la fin de l'entraînement.
3.  **Sélection/Croisement/Mutation :** L'AG sélectionne les paramètres qui ont permis aux agents d'apprendre le mieux/le plus vite, et crée une nouvelle génération de paramètres.
4.  **Cycle :** On répète sur plusieurs générations.

**Gestion du compromis Temps/Performance :**
L'apprentissage par renforcement est lent. L'AG est lent. Combiner les deux est très coûteux.
*   **Solution :** Limiter le nombre d'épisodes d'apprentissage pendant la phase d'évaluation génétique ("Partial Learning"). On ne demande pas à l'agent d'être parfait, mais juste de montrer une bonne *courbe de progression* sur un temps court. Seul le meilleur individu final sera entraîné à fond.
