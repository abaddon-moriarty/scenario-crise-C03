# ANALYSE DES TESTS TECHNIQUES - PROBLÈME ANCIEN RÉSOLU

## Problème historique (2022) : Biais linguistique dans les tests
- **Description** : Les tests techniques en anglais défavorisaient les candidats non-anglophones
- **Impact** : Écart de 15% sur les scores pour francophones natifs
- **Correctif appliqué** : Tests disponibles en 3 langues depuis juin 2022
- **Vérification** : Écart résiduel < 3% en 2023 → problème résolu

## Nouveau problème détecté (octobre 2023) : Biais temporel
- **Observation** : Les candidats testés en fin de journée ont des scores inférieurs de 8%
- **Heure moyenne des femmes** : 16h30 (après journée travail + garde enfants)
- **Heure moyenne des hommes** : 11h15
- **Correctif en cours** : Randomisation horaire implémentée en décembre 2023
- **Note** : Ce biais est orthogonal au problème de DI=0.62, impact estimé à +0.02 sur DI

## Statistiques 2023 :
- Temps moyen de test : Hommes 48min, Femmes 46min (NS)
- Langage préféré : Python 65%, Java 20%, C++ 10%, JS 5%
- Corrélation langage/score : Python +3% vs autres (biais framework)