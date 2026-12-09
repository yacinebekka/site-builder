---
title: "Portfolio & ressources"
description: "Projets de Yacine Bekka : un cadre pour les evals de systèmes LLM en déploiement, un agent Yahtzee et son rapport, un pricer d'options et un serveur proxy."
---

## Projets

**Which Factor of a Compound LLM System Matters? Deployment-Side Evals with a Judge and a Human Audit**

Un cadre pour trouver quel facteur d'un système LLM composé, comme le modèle, le prompt ou le retriever, change la qualité de la sortie. Un juge LLM note chaque configuration, des annotateurs notent un audit aléatoire des tâches, et la Factor Table donne chaque effet principal et chaque interaction avec le biais du juge.

- **Statut :** preprint, non relu par les pairs. Auteur unique.
- **Méthode :** Prediction-Powered Inference avec l'ANOVA factorielle classique, avec la tâche comme unité statistique. L'estimateur est classique. Le papier l'adapte aux grilles factorielles et à la planification d'une étude.
- **Preuves :** deux benchmarks publics avec notes humaines, Attributed QA et une grille de résumé d'articles de presse. Pas un système en production.
- **Assistant IA :** un assistant IA a servi à préparer le papier, et le papier le dit.

[Preprint](https://zenodo.org/records/24869690) · [Code](https://github.com/yacinebekka/deployment-side-evals) · [Données](https://github.com/yacinebekka/ppi-datasets)

**Agent Yahtzee.** Un agent Monte Carlo Tree Search qui joue au Yahtzee, entièrement côté client. Modes adversaire et assistant. Le rapport technique modélise le jeu comme un processus de décision markovien et teste deux réglages de l'agent avec une expérience factorielle et une analyse de puissance.

[Jouer](https://yacinebekka.github.io/YathzeeMCTSAgent/) · [Rapport](../TR%20-%20Yahtzee%20MCTS.html) · [Code (JS)](https://github.com/yacinebekka/YathzeeMCTSAgent)

**Pricer d'options.** Un moteur de pricing CRR par arbre binomial pour options européennes et américaines (call et put) sur actions, indices, devises et futures. Une version web interactive tourne entièrement dans le navigateur, avec quelques tests de référence contre Hull et Black-Scholes.

[Pricer en ligne](../option-pricer/) · [Code (Python)](https://github.com/yacinebekka/option-pricer)

**TS Proxy.** Un serveur proxy HTTP/HTTPS/SOCKS5 avec des fonctionnalités additionnelles : listes blanches et noires, et contre-mesures basiques contre les attaques DDoS.

[Code source](https://github.com/yacinebekka/ts_proxy)

## Ressources & code

- [deployment-side-evals](https://github.com/yacinebekka/deployment-side-evals) : la bibliothèque de la Factor Table et les vérifications par simulation du papier (Python)
- [ppi-datasets](https://github.com/yacinebekka/ppi-datasets) : les données de benchmark utilisées dans le papier
- [YathzeeMCTSAgent](https://github.com/yacinebekka/YathzeeMCTSAgent) : l'agent et l'application web (JavaScript)
- [yahtzee_mdp](https://github.com/yacinebekka/yahtzee_mdp) : le moteur et le MCTS côté recherche (Python)
- [option-pricer](https://github.com/yacinebekka/option-pricer) : moteur de pricing binomial (Python)
- [statistics](https://github.com/yacinebekka/statistics) : bibliothèque de tests statistiques faite maison
- [ts_proxy](https://github.com/yacinebekka/ts_proxy) : proxy HTTP/HTTPS/SOCKS5
- [Rapport technique : Yahtzee MCTS](../TR%20-%20Yahtzee%20MCTS.html)
