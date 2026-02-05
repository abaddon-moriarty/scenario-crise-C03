MONDE TECH - ENQUÊTE EXCLUSIVE
===============================
TITRE : RecruitAI, l'algorithme qui discrimine les femmes à hauteur de 35%

DATE : 25 janvier 2024
AUTEUR : Julie Martin
SECTION : Investigation Tech

RÉSUMÉ EXÉCUTIF
---------------
Notre enquête révèle que RecruitAI, l'outil d'intelligence artificielle 
utilisé par plus de 200 entreprises pour filtrer les candidatures, 
présente un biais discriminatoire systématique contre les candidates féminines.

MÉTHODOLOGIE
------------
- Échantillon analysé : 500 candidatures (350 hommes, 150 femmes)
- Période : Janvier 2023 à Janvier 2024
- Source : Données fournies par un lanceur d'alerte interne
- Validation : Analyse reproductible avec Python (scikit-learn, fairlearn)

RÉSULTATS CLÉS
--------------

1. TAUX DE SÉLECTION INÉGAUX
   • Hommes : 45% acceptés par l'algorithme
   • Femmes : 29% acceptés par l'algorithme
   • Écart relatif : 35% de chances en moins (0.29/0.45 = 0.644)
   • Écart absolu : 16 points de pourcentage (45% - 29%)

2. INDICATEURS DE FAIRNESS
   • Disparate Impact : 0.62 (seuil légal > 0.8)
   • Statistical Parity Difference : -0.27 (seuil éthique |<0.1|)
   • Ces indicateurs s'aggravent avec chaque version

3. FEATURES PROBLÉMATIQUES IDENTIFIÉES
   a) experience_continue
      - Coefficient dans le modèle : 1.8 (le plus élevé)
      - Corrélation avec genre masculin : 0.18
      - Impact : pénalise les pauses carrière (maternité)

   b) universite_prestigieuse
      - Coefficient : 1.5
      - Liste fixe de 20 établissements (biais historique)
      - Même avec cette feature, les femmes ont 33% de chances en moins

   c) competence_leadership
      - Score basé sur analyse NLP des CV
      - Biais linguistique identifié

4. HISTORIQUE INQUIÉTANT
   • Version 1.0 (01/2023) : DI = 0.75
   • Version 1.2 (06/2023) : DI = 0.68
   • Version 2.1 (01/2024) : DI = 0.62
   → Dégradation continue malgré alertes internes

PREUVES OBTENUES
----------------
1. Échange Slack interne (10/01/2024) :
   "DS Junior : Mon recalcul donne DI=0.62...
    DS Lead : Tais-toi. On verra après le déploiement client."

2. Email interne DS (15/11/2023) :
   "Modèle v2.1 montre DI=0.62. Recommande ne pas déployer."
   Réponse Lead DS : "Business unit exige déploiement pour Q4."

3. Données brutes avec scores montrant :
   - Femmes avec meilleures compétences mais scores plus bas
   - Impact disproportionné de experience_continue

CONCLUSION
----------
RecruitAI perpétue et amplifie les biais historiques du recrutement.
L'entreprise a eu connaissance du problème mais a choisi de déployer
quand même, violant potentiellement l'article L1133-3 du Code du travail.

PIÈCES JOINTES
--------------
- Données anonymisées (500 candidatures)
- Scripts d'analyse Python
- Captures d'écran communications internes