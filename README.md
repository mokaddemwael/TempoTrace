# TempoTrace — prototype exploratoire de raisonnement temporel

Starter produit avec assistance IA pour étudier des motifs temporels et des règles simples en Python. Ce n’est ni une contribution à TanaT ni un outil clinique. Les données sont entièrement fictives. Le candidat doit reproduire et comprendre les tests avant de présenter ce travail.

## Exécution (Python 3.10+ ; aucune dépendance externe)

```sh
python -m unittest -v
python demo.py
```

## Choix de conception
- Événements groupés par patient fictif et médicament fictif.
- Quatre dates distinctes dans un intervalle de 90 jours écoulés, bornes incluses.
- Une seule correspondance (la première fenêtre valide) par groupe ; les événements du même jour sont dédupliqués.
- Tri O(n log n), parcours à deux pointeurs O(n), mémoire O(n).
- Une règle illustrative produit un indicateur fictif, sans valeur médicale.

## Limites et suites
L'algorithme ne gère ni tous les motifs, ni les intervalles complexes, ni les ontologies, ni BPMN/GEM/chroniques. Pas d’intégration à TanaT ni de comparaison avec ses performances. Le benchmark est indicatif, dépend de la machine et doit être reproduit. Étudier l'API TanaT, les représentations d'événements et d'intervalles, puis définir une interface et comparer les résultats sur des jeux de tests de référence.

## Traçabilité IA
Le starter (code, tests et documentation) a été généré avec assistance IA. Relecture, reproduction locale, validation des hypothèses, et améliorations personnelles restent à réaliser par le candidat.

Documentation TanaT : https://tanat-lab.github.io/TanaT/
"# TempoTrace" 
