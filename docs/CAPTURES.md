# Index des preuves visuelles de la console

Cet index recense **uniquement** les captures réellement versionnées dans `docs/captures/`
et les associe aux dix écrans de la console Streamlit. Il complète
[`docs/INTERFACE.md`](INTERFACE.md) et [`docs/DEPLOIEMENT.md`](DEPLOIEMENT.md) sans
substituer une capture à une vérification en direct.

## 1. Captures disponibles

| Écran | Fichier | Ce que le correcteur doit observer | Source des données |
|---|---|---|---|
| 9 — Règles d'association | [`captures/07_regles_association.png`](captures/07_regles_association.png) | KPI (règles retenues, lift maximal, support maximal, confiance moyenne), curseurs support/confiance/lift, recherche, tableau triable et top règles par lift en barres horizontales | [`results/association_rules.csv`](../results/association_rules.csv) |
| 10 — Surveillance du drift | [`captures/08_surveillance_drift.png`](captures/08_surveillance_drift.png) | Badges PSI et KS, PSI et son seuil, statistique KS et p-value, alpha, effectifs 8 000 / 2 000, moyennes et figure de distribution | [`results/drift_report.csv`](../results/drift_report.csv), [`reports/figures/44_drift_probabilities.png`](../reports/figures/44_drift_probabilities.png) |

![Écran 9 — Règles d'association : KPI, filtres, tableau et top règles par lift](captures/07_regles_association.png)

![Écran 10 — Surveillance du drift : badges PSI/KS, KPI, figure et rapport détaillé](captures/08_surveillance_drift.png)

**Seules deux captures sont versionnées ; les autres écrans sont vérifiables par leur
code, [`tests/test_app_smoke.py`](../tests/test_app_smoke.py),
[`docs/INTERFACE.md`](INTERFACE.md) et le lancement local. Aucune capture n'a été inventée.**

Sources de preuve complémentaires déjà versionnées : [`docs/INTERFACE.md`](INTERFACE.md),
[`docs/DEPLOIEMENT.md`](DEPLOIEMENT.md), [`tests/test_app_smoke.py`](../tests/test_app_smoke.py),
[`results/association_rules.csv`](../results/association_rules.csv) avec
[`reports/figures/43_association_rules.png`](../reports/figures/43_association_rules.png),
et [`results/drift_report.csv`](../results/drift_report.csv) avec
[`reports/figures/44_drift_probabilities.png`](../reports/figures/44_drift_probabilities.png).

## 2. Cartographie des 10 écrans

| # | Écran | Fichier | Preuve disponible |
|---|---|---|---|
| 1 | Accueil | [`app/Home.py`](../app/Home.py) | code + [`tests/test_app_smoke.py`](../tests/test_app_smoke.py) + [`docs/INTERFACE.md`](INTERFACE.md) |
| 2 | Qualité & outliers | [`app/pages/0_Qualite_Donnees.py`](../app/pages/0_Qualite_Donnees.py) | code + [`tests/test_app_smoke.py`](../tests/test_app_smoke.py) + [`docs/INTERFACE.md`](INTERFACE.md) |
| 3 | Exploration RH | [`app/pages/1_Dashboard.py`](../app/pages/1_Dashboard.py) | code + [`tests/test_app_smoke.py`](../tests/test_app_smoke.py) + [`docs/INTERFACE.md`](INTERFACE.md) |
| 4 | Prédiction individuelle | [`app/pages/2_Prediction.py`](../app/pages/2_Prediction.py) | code + [`tests/test_app_smoke.py`](../tests/test_app_smoke.py) + [`docs/INTERFACE.md`](INTERFACE.md) |
| 5 | Performance modèles | [`app/pages/3_Performance_Modeles.py`](../app/pages/3_Performance_Modeles.py) | code + [`tests/test_app_smoke.py`](../tests/test_app_smoke.py) + [`docs/INTERFACE.md`](INTERFACE.md) |
| 6 | Facteurs de démission | [`app/pages/4_Facteurs_Demission.py`](../app/pages/4_Facteurs_Demission.py) | code + [`tests/test_app_smoke.py`](../tests/test_app_smoke.py) + [`docs/INTERFACE.md`](INTERFACE.md) |
| 7 | Prédiction en lot | [`app/pages/5_Prediction_en_lot.py`](../app/pages/5_Prediction_en_lot.py) | code + [`tests/test_app_smoke.py`](../tests/test_app_smoke.py) + [`docs/INTERFACE.md`](INTERFACE.md) |
| 8 | À propos | [`app/pages/6_A_Propos.py`](../app/pages/6_A_Propos.py) | code + [`tests/test_app_smoke.py`](../tests/test_app_smoke.py) + [`docs/INTERFACE.md`](INTERFACE.md) |
| 9 | Règles d'association | [`app/pages/7_Regles_Association.py`](../app/pages/7_Regles_Association.py) | [capture](captures/07_regles_association.png) + [`tests/test_app_smoke.py`](../tests/test_app_smoke.py) |
| 10 | Surveillance du drift | [`app/pages/8_Surveillance_Drift.py`](../app/pages/8_Surveillance_Drift.py) | [capture](captures/08_surveillance_drift.png) + [`tests/test_app_smoke.py`](../tests/test_app_smoke.py) |

## 3. Comment vérifier en direct

Depuis la racine du dépôt :

```bash
python -m venv venv
venv\Scripts\activate          # Linux/macOS : source venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run app/Home.py
```

Vérification de santé du serveur :

```bash
curl http://localhost:8501/_stcore/health
```

Les deux écrans disposant d'une capture sont accessibles directement :

- `http://localhost:8501/Regles_Association`
- `http://localhost:8501/Surveillance_Drift`

La console lit les artefacts versionnés : elle **ne réentraîne aucun modèle** et
**ne recalcule aucune métrique**. Les calculs restent dans `src/` et `scripts/`.

## 4. Anonymat et périmètre

Les captures proviennent d'un jeu **synthétique** : elles ne montrent aucune donnée
personnelle réelle, aucun nom, prénom, e-mail, matricule ou jeton, et ne fondent
aucune décision RH. Elles illustrent uniquement le fonctionnement pédagogique de
l'interface.

Pour le lancement complet, les ports et l'avertissement académique, consulter
[`docs/DEPLOIEMENT.md`](DEPLOIEMENT.md). Pour l'usage prévu, les données, les
métriques et les limites du bundle de décision, consulter
[`docs/MODEL_CARD.md`](MODEL_CARD.md).
