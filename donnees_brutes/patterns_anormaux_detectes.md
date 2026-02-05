# PATTERNS ANORMAUX DÉTECTÉS

## 1. Effet "langage de programmation"
- **Observation** : Candidats Python ont +7% de score modèle vs Java/C++
- **Explication possible** : Tests techniques optimisés pour Python
- **Impact sur DI** : Négligeable (distribution langage similaire H/F)
- **Statut** : En cours d'analyse, correction prévue Q2

## 2. Variation temporelle des scores
- **Pattern** : Scores 3% plus élevés en début de mois vs fin de mois
- **Hypothèse** : Fatigue des correcteurs en fin de période
- **Vérification** : Pas de corrélation avec genre (p=0.42)
- **Action** : Randomisation des corrections implémentée en décembre

## 3. Anomalie géographique
- **Région Sud-Est** : Scores moyens +5% vs autres régions
- **Cause suspectée** : Centres de test mieux équipés
- **Impact fairness régional** : DI_region = 0.88 (acceptable)
- **Note** : Surveiller mais pas prioritaire

## 4. Problème de calibration test "soft skills"
- **Incohérence** : Score soft skills ne corrèle pas avec expérience (r=0.08)
- **Suspicion** : Questions trop théoriques, pas adaptées séniors
- **Impact** : Léger biais âge (DI_age=0.91) mais pas genre
- **Correction** : Révision des questions en cours

## 5. Biais "école d'ingénieur vs université"
- **Écart** : +12% pour les écoles d'ingénieurs vs universités
- **Explication** : Curriculum plus aligné avec tests techniques
- **Effet indirect sur genre** : Écoles d'ingé = 70% H, donc impact indirect
- **Quantification** : Explique environ 0.04 sur le DI de 0.62

## 6. Traitement des valeurs manquantes
- **Pattern** : Valeurs NULL traitées différemment selon la source des données
- **Exemple** : CV uploadés vs CV LinkedIn → parsers différents
- **Impact sur genre** : Les femmes utilisent plus LinkedIn (55% vs 45%)
- **Biais introduit** : Scores techniques légèrement sous-évalués pour les CV LinkedIn
- **Correctif** : Unification des parsers en octobre 2023
- **Impact résiduel** : Négligeable après correction

## 7. Effet heure de test
- **Observation** : Tests passés après 17h ont scores moyens -8%
- **Explication** : Correcteurs fatigués en fin de journée
- **Distribution temporelle** : 
  - Hommes : 25% après 17h
  - Femmes : 65% après 17h (après journée travail + garde enfants)
- **Impact calculé** : Pourrait expliquer -0.02 sur DI
- **Correctif** : Randomisation horaire implémentée en novembre 2023
- **Vérification** : Biais réduit mais pas éliminé