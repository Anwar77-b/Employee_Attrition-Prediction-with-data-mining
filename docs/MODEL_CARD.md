# Model card — Prédiction de l'attrition des employés

> [!WARNING]
> Modèle **académique** entraîné sur un jeu **synthétique**. Les sorties ne doivent jamais servir à une décision RH réelle.

Cette fiche documente le bundle de décision d'attrition, ses données, ses contrats, ses résultats observés et ses limites. Toutes les valeurs citées proviennent des CSV versionnés dans `results/` et du rapport [`docs/rapport/rapport.md`](rapport/rapport.md).

## 1. Usage prévu

- **Usage autorisé** : aide académique à la priorisation de l'analyse sur un jeu synthétique de 10 000 employés, pour illustrer la classification supervisée, l'évaluation en classe rare, les règles d'association et la surveillance hors ligne.
- **Interdiction explicite** : les probabilités et décisions issues du bundle ne doivent **pas** être utilisées pour une décision RH réelle. Elles n'autorisent ni automatisation de licenciement, ni notation individuelle, ni classement de collaborateurs.
- Le modèle produit une probabilité de départ `Yes` et une décision binaire au seuil du bundle : un indicateur statistique agrégé, pas un jugement.

## 2. Données

| Propriété | Valeur observée |
|---|---|
| Jeu brut | 10 000 lignes × 14 colonnes, origine **synthétique** |
| Variables explicatives `X` | 12 colonnes (`src/preprocessing.FEATURE_COLS`) |
| Exclusions de `X` | `EmployeeID` (identifiant) et `Attrition` (cible) |
| Encodage de la cible | `No → 0`, `Yes → 1` |
| Classe positive | 903 employés « Yes », soit 9,03 % |
| Qualité | aucune valeur manquante, aucun doublon détecté |

La proportion de 9,03 % de positifs impose une évaluation adaptée aux classes rares : les métriques brutes au seuil par défaut sont peu informatives.

## 3. Modèle et entraînement

- **Contrat d'interface** : un seul `Pipeline` scikit-learn par modèle ; `predict_proba` renvoie la probabilité de la classe `Yes` (indice 1) ; six clés imposées (`ZeroR`, `KNN`, `DecisionTree`, `RandomForest`, `NaiveBayes`, `SVM`).
- **Prévention des fuites** : préparation, encodage et normalisation intégrés au `Pipeline` et estimés dans chaque pli de `StratifiedKFold(n_splits=5, shuffle=True, random_state=42)`. Séparation stratifiée 80 % / 20 % avec graine 42.
- **Protocoles** : le pipeline du guide sélectionne sur le F1 moyen en validation croisée parmi les six modèles imposés ; l'analyse étendue définit **14 configurations** et évalue **9 variantes** avec le même découpage, en sélectionnant sur la précision moyenne (*Average Precision*, AP).
- **Seuil** : optimisé sur les prévisions de validation avant évaluation sur le test dans l'analyse étendue. Le bundle applicatif `{model, threshold, ...}` chargé par `src.models.load_bundle` conserve `threshold = 0,5` pour l'artefact historique du guide.

## 4. Métriques observées

### 4.1 Référence et meilleur modèle de l'analyse étendue

| Source CSV | Modèle | ROC-AUC | PR-AUC | F1 optimisé | IC 95 % ROC-AUC |
|---|---|---:|---:|---:|---|
| `results/model_comparison.csv` | `Zero-R` (référence) | 0,5000 | 0,0905 | 0,0000 | [0,500 ; 0,500] |
| `results/tableau_metriques_rapport.csv` | `Gradient Boosting` | 0,664841 | 0,173230 | 0,252730 | [0,622 ; 0,705] |

Pour `Gradient Boosting`, au seuil optimisé de 0,117609 : précision 0,176087, rappel 0,447514 et F1 0,252730. Au **seuil 0,5**, tous les F1 bruts de `results/model_comparison.csv` sont nuls : avec 9,03 % de positifs, prédire la classe majoritaire domine. L'analyse étendue optimise donc le seuil par modèle sur la validation, puis le fige avant le test.

### 4.2 Contrôles complémentaires

| Contrôle | Source CSV | Valeurs observées |
|---|---|---|
| Règles d'association | `results/association_rules.csv` | 100 règles ; lift maximal 3,451345 (`JobLevel=4 → MonthlyIncome=Q4`) ; confiance moyenne 0,4131 |
| Dérive des scores | `results/drift_report.csv` | PSI 0,001053 (seuil 0,20) ; KS 0,007125 ; p = 0,999997 (alpha 0,05) ; alerte globale `False` ; référence/courant 8 000 / 2 000 |
| Distance de Minkowski | `results/minkowski_comparison.csv` | `p = 3` : AP 0,134685, ROC-AUC 0,579625 ; euclidienne `p = 2` : AP 0,137298 — pas de supériorité stable |

## 5. Limitations et biais

- **Signal prédictif faible** : PR-AUC de 0,1732 contre 0,0905 pour `Zero-R` ; le modèle dépasse la référence mais reste de portée limitée.
- **Déséquilibre de classe** : 9 % de positifs ; les métriques au seuil 0,5 sont trompeuses et le seuil optimisé dépend du protocole de validation.
- **Données synthétiques** : les relations du jeu fictif ne sont pas transférables à une population réelle ni à une autre organisation.
- **Associations non causales** : les 100 règles décrivent des co-occurrences structurelles, sans lien de causalité ni recommandation d'action.
- **Surveillance hors ligne** : PSI et KS comparent deux fenêtres déterministes du même jeu statique (8 000 / 2 000) ; ce contrôle de mécanisme ne prouve **pas** l'absence de dérive en production et ne surveille pas directement la relation entre variables et cible.

## 6. Éthique

Aucune donnée personnelle réelle n'est utilisée ni produite : les livrables (textes, CSV, figures, captures) ne contiennent aucun nom, prénom, e-mail, matricule ou jeton. Aucune décision RH n'est automatisée. L'interprétation et toute action éventuelle relèvent de la responsabilité humaine, dans un cadre pédagogique explicitement signalé dans l'interface.

## 7. Reproductibilité

Depuis la racine du dépôt, avec les dépendances de `requirements.txt` :

```bash
python scripts/train_pipeline.py         # bundle applicatif et comparaison des six modèles
python scripts/run_association_rules.py  # results/association_rules.csv et figure 43
python scripts/monitor_drift.py          # results/drift_report.csv et figure 44
python scripts/compare_minkowski.py      # results/minkowski_comparison.csv
python -m pytest tests -q                # 93 tests
```

Documentation complémentaire : [`docs/rapport/rapport.md`](rapport/rapport.md), [`docs/ARCHITECTURE.md`](ARCHITECTURE.md), [`docs/GRILLE_EVALUATION.md`](GRILLE_EVALUATION.md).
