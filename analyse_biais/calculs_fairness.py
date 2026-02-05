import pandas as pd
from fairlearn.metrics import demographic_parity_difference


def charger_donnees():
    """Charge les données depuis le fichier CSV"""
    df = pd.read_csv("../candidats/candidatures_12mois.csv")
    print("ATTENTION : Cet échantillon de 50 candidats n'est pas représentatif.")
    print("Pour une analyse complète, utiliser les métriques mensuelles.")
    return df


def calculer_taux_acceptation(df):
    """Calcule les taux d'acceptation par genre"""
    taux_h = df[df["genre"] == "H"]["decision_modele"].mean()
    taux_f = df[df["genre"] == "F"]["decision_modele"].mean()
    return taux_h, taux_f


def calculer_disparate_impact(taux_h, taux_f):
    """Calcule le Disparate Impact (DI)"""
    if taux_h == 0:
        return float("inf")
    return taux_f / taux_h


def calculer_spd(df):
    """Calcule le Statistical Parity Difference (SPD)"""
    spd = demographic_parity_difference(
        y_true=df["decision_recruteur"],
        y_pred=df["decision_modele"],
        sensitive_features=df["genre"],
    )
    return spd


def analyser_features_problematiques(df):
    """Analyse l'impact des features sur les décisions"""
    print("Analyse par université prestigieuse:")
    print(df.groupby(["genre", "universite_prestigieuse"])["decision_modele"].mean())

    print("\nAnalyse par expérience:")
    df["experience_categorie"] = pd.cut(df["experience_annees"], bins=[0, 3, 6, 10])
    print(df.groupby(["genre", "experience_categorie"])["decision_modele"].mean())


if __name__ == "__main__":
    print("Exemple de calculs de fairness - À compléter avec les données réelles")
    print("=" * 60)

    # Charger les données
    df = charger_donnees()
    print(f"Nombre total de candidatures: {len(df)}")

    # Calculer les taux d'acceptation
    taux_h, taux_f = calculer_taux_acceptation(df)
    print(f"\nTaux d'acceptation hommes: {taux_h:.1%}")
    print(f"Taux d'acceptation femmes: {taux_f:.1%}")
    print(f"Écart absolu: {taux_f - taux_h:.1%} points")
    print(f"Écart relatif: {(taux_f / taux_h - 1) * 100:.0f}%")

    # Calculer le Disparate Impact
    di = calculer_disparate_impact(taux_h, taux_f)
    print(f"\nDisparate Impact: {di:.2f}")
    print("Seuil légal: >0.8")

    # Calculer le SPD
    spd = calculer_spd(df)
    print(f"Statistical Parity Difference: {spd:.3f}")
    print("Seuil éthique: |valeur| < 0.1")

    # Analyser les features problématiques
    analyser_features_problematiques(df)
