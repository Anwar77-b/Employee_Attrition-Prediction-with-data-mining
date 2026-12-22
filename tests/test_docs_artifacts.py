from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]

KEY_DOCS = [
    "docs/rapport/rapport.md",
    "docs/Rapport_MiniProject.pdf",
    "docs/Rapport_Projet.pdf",
    "docs/TRACABILITE.md",
    "docs/CHANGELOG.md",
    "docs/ARCHITECTURE.md",
    "docs/GRILLE_EVALUATION.md",
    "docs/PLAN_PROJET.md",
    "docs/INTERFACE.md",
    "docs/DEPLOIEMENT.md",
    "docs/ASSOCIATION_DRIFT.md",
]

KEY_VISUALS = [
    "reports/figures/43_association_rules.png",
    "reports/figures/44_drift_probabilities.png",
    "docs/captures/07_regles_association.png",
    "docs/captures/08_surveillance_drift.png",
]


def test_key_docs_exist():
    for rel in KEY_DOCS:
        path = ROOT / rel
        assert path.is_file(), f"Livrable manquant: {rel}"


def test_visual_artifacts_exist():
    for rel in KEY_VISUALS:
        path = ROOT / rel
        assert path.is_file(), f"Artefact visuel manquant: {rel}"


def test_key_result_csvs_readable():
    expected_columns = {
        "results/association_rules.csv": {
            "support",
            "confidence",
            "lift",
            "antecedent",
            "consequent",
        },
        "results/drift_report.csv": {"psi", "ks_statistic", "ks_pvalue", "alert"},
        "results/minkowski_comparison.csv": {"metric", "p", "AP_test", "ROC_AUC_test"},
    }

    for rel, columns in expected_columns.items():
        df = pd.read_csv(ROOT / rel)
        assert len(df) > 0, f"CSV vide: {rel}"
        missing = columns - set(df.columns)
        assert not missing, f"Colonnes manquantes dans {rel}: {sorted(missing)}"

    model_df = pd.read_csv(ROOT / "results/model_comparison.csv")
    assert len(model_df) > 0, "CSV vide: results/model_comparison.csv"
    cols = {c.lower() for c in model_df.columns}
    has_model_name = any(c in cols for c in {"modèle", "modele", "model", "nom", "name"})
    has_roc_auc = "roc_auc" in cols
    assert has_model_name, (
        "Colonne nom/modèle manquante dans results/model_comparison.csv: "
        f"{list(model_df.columns)}"
    )
    assert has_roc_auc, (
        "Colonne roc_auc manquante dans results/model_comparison.csv: "
        f"{list(model_df.columns)}"
    )


def test_report_source_mentions_key_sections():
    report = (ROOT / "docs/rapport/rapport.md").read_text(encoding="utf-8")
    for needle in [
        "Règles d'association",
        "Surveillance de la dérive",
        "Minkowski",
        "93 tests",
        "EmployeeID",
    ]:
        assert needle in report, f"Section/mention manquante dans le rapport: {needle}"
