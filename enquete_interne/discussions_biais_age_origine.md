# DISCUSSIONS INTERNES SUR AUTRES BIAIS - NOVEMBRE 2023

## Email thread : "Biais âge détecté dans v2.0"
**De** : fairness-team@recruitai.com
**À** : tech-leads@recruitai.com
**Date** : 2023-11-22 11:30
**Objet** : Modèle pénalise les candidats >45 ans

Analyse préliminaire montre :
- Taux acceptation : 38% (20-35 ans) vs 22% (>45 ans)
- DI_age = 0.58 (grave)
- Cause suspectée : Feature "langues" pénalise (moins de langues pour seniors)
- Action : Audit priorité moyenne, correction prévue Q1 2024

**Réponse DS Lead** : "Priorité basse. Moins de 5% des candidats >45 ans. Focus sur biais genre d'abord."

## Slack - Canal #fairness-research
[2023-12-03 15:45] Researcher_1 : "Nouveau pattern : candidats région Paris vs Province"
[2023-12-03 15:46] Researcher_1 : "DI_region = 0.66 pour postes tech (avantage Paris)"
[2023-12-03 15:48] DS_Senior : "C'est attendu - bassin d'emploi. Pas un biais algorithmique."
[2023-12-03 15:50] Researcher_1 : "Mais le modèle pourrait amplifier les inégalités géographiques"
[2023-12-03 15:52] DS_Lead : "Marquer comme 'connu, pas prioritaire'. On se concentre sur genre."

## Email : "Biais linguistique - urgence"
**De** : nlp-team@recruitai.com  
**À** : ds-lead@recruitai.com  
**Date** : 2023-05-20  
**Objet** : Notre analyse NLP pénalise les formulations féminines

Notre analyse montre que le modèle sous-évalue les compétences leadership
des femmes car elles utilisent des formulations différentes :

- Hommes : "J'ai dirigé une équipe de 10 personnes" → score 85
- Femmes : "J'ai coordonné le travail d'une équipe de 10 personnes" → score 60

Le même concept, une différence de 25 points (30% de baisse).

**Analyse** : Notre dictionnaire contient 50 mots avec connotation masculine/stéréotypée.

**Action prise** : 
1. Création d'un nouveau dictionnaire neutre
2. Correction déployée le 15/07/2023
3. Vérification : écart réduit à 8 points (10%)

**Impact sur DI** : Amélioration de +0.03 selon tests.

## Note interne - Biais éducatif
**Date** : 2024-01-08
**Auteur** : Équipe Analytics
**Titre** : Les diplômés de certaines écoles ont 40% plus de chances

Liste des écoles sur-représentées :
- École Polytechnique : +42%
- HEC : +38%
- Centrale Paris : +35%
- Écoles moins connues : -15%

**Recommandation** : Revisiter la liste "universite_prestigieuse"
**Statut** : En attente de validation comité éthique
**Lien avec biais genre** : Ces écoles ont 70% d'hommes → pourrait expliquer partie du biais