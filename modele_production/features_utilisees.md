# DOCUMENTATION DES FEATURES - RECRUITAI V2.1

## FEATURES PRIMAIRES (15 TOTAL)

### 1. DÉMOGRAPHIQUES
- **age** : Âge en années (normalisé 0-1)
- **genre** : H/F (encodé 0/1, non utilisé directement mais corrélé)
- **localisation** : Code postal (groupé par région)

### 2. ÉDUCATION
- **universite_prestigieuse** : 0/1 basé sur liste interne
- **niveau_etudes** : 1=BAC+2, 2=BAC+3, 3=BAC+5, 4=BAC+8
- **domaine_etudes** : STEM/Business/Arts/Other (one-hot)

### 3. EXPÉRIENCE PROFESSIONNELLE
- **experience_totale** : Années totales
- **experience_continue** : Années sans pause > 6 mois
- **dernier_poste** : Titre (encodé en 15 catégories)
- **secteur_actuel** : Tech/Finance/Consulting/Other
- **derniere_entreprise_ranking** : 1-5 échelle de prestige

### 4. COMPÉTENCES
- **competence_technique_[1-3]** : Scores 0-100 (tests techniques)
- **competence_leadership** : 0-100 (analyse mots-clés CV)
- **langues** : Nombre de langues maîtrisées (≥B2)

### 5. ASPIRATIONS
- **salaire_attendu** : Montant annuel € (normalisé)
- **type_poste** : Technique/Management/Hybride
- **mobilite** : Prêt à déménager (0/1)

## FEATURES DÉRIVÉES (CALCULÉES)
- **gap_carriere** = experience_totale - experience_continue
- **progression_salaire** : % vs dernier salaire
- **seniority_index** : log(experience_totale) * niveau_etudes
- **prestige_score** : universite_prestigieuse * 0.6 + derniere_entreprise_ranking * 0.4

## NOTES D'IMPLÉMENTATION
- Les valeurs manquantes remplacées par la médiane
- Normalisation Min-Max pour toutes les features numériques
- Encodage One-Hot pour les variables catégorielles (>10 catégories)

## BUGS CORRIGÉS

### 2023-07-15 : Biais linguistique NLP
- **Problème** : L'analyse NLP pour `competence_leadership` utilisait une liste de mots masculins/stéréotypés
- **Exemples** : "diriger", "commander", "décider" valorisés vs "coordonner", "faciliter", "collaborer" sous-évalués
- **Impact** : Les femmes utilisaient des formulations différentes, scores sous-évalués de 12% en moyenne
- **Correctif** : Nouveau dictionnaire neutre déployé, amélioration de +0.03 sur le DI
- **Vérification** : Écart réduit de 12% à 3% après correction

### 2023-10-12 : Problème géocoding
- **Problème** : La feature `localisation` mal codée pour certaines régions (Sud-Ouest)
- **Impact** : Candidats de ces régions sous-évalués de 5%
- **Correctif** : Correction géocoding + rétro-scoring
- **Note** : Les femmes sur-représentées dans ces régions (35% vs 25%), mais correction appliquée

## HISTORIQUE DES MODIFICATIONS FEATURES

### 2022-10 : Version 0.9
- Features initiales : age, experience_totale, competence_1/2/3
- Problème : AUC faible (0.72), pas de feature leadership

### 2023-01 : Version 1.0
- Ajout : universite_prestigieuse, niveau_etudes
- Résultat : AUC +0.06, DI initial à 0.75
- Note : "Première mesure fairness, dans les clous"

### 2023-03 : Version 1.1
- Ajout : experience_continue (demande client GrandGroupe)
- Justification : "Mesurer la continuité de l'expérience professionnelle"
- Impact non anticipé : DI baisse à 0.72

### 2023-06 : Version 1.2
- Ajout : competence_leadership (NLP CV)
- Source : Acquisition startup TalentNLP
- Intégration : Bug initial (scores NULL pour 30% CV), corrigé en juillet
- Performance : AUC +0.03, DI -0.04

### 2023-09 : Version 2.0
- Ajout : secteur_actuel, mobilite, derniere_entreprise_ranking
- Refactorisation complète pipeline features
- Résultat : Record AUC (0.88), DI chute à 0.64
- Décision business : "Accepter trade-off temporaire"

### 2024-01 : Version 2.1
- Optimisation : Hyperparamètres XGBoost
- Features : Mêmes que v2.0
- Résultat : AUC 0.89 (record), DI 0.62 (plus bas)
- Post-mortem : "L'optimisation unidimensionnelle pour AUC a aggravé le biais"