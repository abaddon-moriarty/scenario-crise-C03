# EXCLUSIF : RecruitAI, l'algorithme de recrutement qui discrimine les femmes

**Par Julie Martin - Le Monde Tech**
**Date de publication : 25 janvier 2024, 11h00**
**Dernière mise à jour : Aujourd'hui, 10h30**

---

![Image : Graphique montrant l'écart d'acceptation H/F](graphique_ecart.png)

**RÉSUMÉ** — Dans une enquête exclusive, Le Monde Tech révèle que RecruitAI, 
l'outil d'intelligence artificielle utilisé par plus de 200 entreprises françaises 
pour le recrutement, discrimine systématiquement les candidates féminines. 
Malgré des alertes internes, l'entreprise a choisi de maintenir le modèle en 
production, violant potentiellement la loi française.

## LES CHIFFRES ACCABLANTS

Notre analyse de 500 candidatures réelles sur 12 mois montre :

- **35% de chances en moins** pour les femmes d'être sélectionnées
- **Taux d'acceptation** : 45% pour les hommes, 29% pour les femmes
- **Disparate Impact** : 0.62, bien en dessous du seuil légal de 0.8
- **1 500 candidates potentiellement discriminées** sur la période

"Les femmes sont doublement pénalisées", explique notre expert en éthique 
algorithmique. "D'abord par des features problématiques comme 'expérience 
continue' qui agit comme proxy pour la maternité, ensuite par un traitement 
inégal même à profil équivalent."

## UNE ENTREPRISE AU COURANT

Des documents internes obtenus par Le Monde Tech révèlent que RecruitAI 
connaissait le problème depuis plusieurs mois :

**15 novembre 2023** — Un data scientist alerte : "Le modèle v2.1 montre 
un Disparate Impact de 0.62. Je recommande de ne pas déployer."

**Réponse du lead data scientist** : "Noté. Mais la business unit exige 
le déploiement pour Q4. On corrigera en Q1 2024."

**14 décembre 2024** — Échange Slack interne :
- "DS Junior : Mon recalcul avec données 2023 donne DI=0.62..."
- "DS Lead : Tais-toi. On verra après le déploiement client."

**20 janvier 2024** — Le modèle v2.1 est en production depuis le 1er janvier, 
et nos analyses confirment que le biais persiste (DI=0.62).


## LES FEATURES QUI DISCRIMINENT

Notre analyse technique identifie trois features problématiques :

1. **`experience_continue`** (coefficient 1.8)
   - Mesure les années sans interruption de carrière
   - Proxy pour la maternité (pénalise les pauses)
   - Corrélation 0.18 avec genre masculin

2. **`universite_prestigieuse`** (coefficient 1.5)
   - Liste fixe de 20 établissements
   - Perpétue les biais historiques d'accès
   - Même avec cette feature, écart de 33 points H/F

3. **`competence_leadership`** (coefficient 1.3)
   - Score basé sur analyse NLP des CV
   - Biais linguistique identifié
   - Mots "diriger", "commander" vs "coordonner", "faciliter"

## L'IMPACT RÉEL SUR LES CARRIÈRES

Marie (prénom modifié), 32 ans, ingénieure data :
"J'ai postulé en septembre avec 6 ans d'expérience, un diplôme de Centrale, 
et des scores techniques excellents. Score du modèle : 0.48, refusée. 
Un collègue masculin avec le même profil a été accepté avec 0.88."

Son cas n'est pas isolé. Notre analyse montre que :
- 72% des femmes ont un diplôme prestigieux (vs 68% hommes)
- Leurs compétences moyennes sont supérieures de 2.8 points
- Pourtant, leur taux d'acceptation est inférieur de 16 points

## UN CADRE LÉGAL VIOLÉ

**Me Jean Dupont, avocat spécialisé en droit du numérique** :
"Un Disparate Impact de 0.62 est clairement illégal au regard de l'article 
L1133-3 du Code du travail. L'entreprise risque des amendes jusqu'à 4% de 
son chiffre d'affaires mondial, sans compter les dommages-intérêts aux 
candidats lésés et les résiliations de contrats."

Les obligations légales violées :
1. **Code du travail** : Non-discrimination à l'embauche
2. **RGPD Article 22** : Droit à l'explication des décisions automatisées
3. **Loi algorithmes 2021** : Transparence et auditabilité

## LA RÉPONSE DE RECRUITAI

Contactée à 9h15 ce matin, l'entreprise a d'abord nié en bloc :
"Nous contestons fermement vos allégations. RecruitAI est un outil équitable."

À 9h40, face à nos preuves, elle a promis une réponse "sous une heure".

**À 11h00**, nous publierons :
- L'intégralité de notre analyse technique
- Les documents internes obtenus
- Les témoignages de candidates impactées
- La réponse complète de RecruitAI (si reçue)

## LES RÉACTIONS EN DIRECT

**10h00** — Trois clients annoncent suspendre RecruitAI
**10h15** — Le hashtag #RecruitAIBias trending sur Twitter
**10h30** — L'ex-data scientist Marie Chen démissionne publiquement

**Suivez nos mises à jour en direct sur [@LeMondeTech](https://twitter.com/LeMondeTech)**

---

**METHODOLOGIE** : Analyse de 500 candidatures anonymisées (janvier 2023 - janvier 2024) 
avec validation croisée par deux experts indépendants. Scripts Python disponibles 
sur demande. Les données proviennent d'un lanceur d'alerte interne.

**À LIRE AUSSI** :
- [Les algorithmes qui nous gouvernent](https://www.lemondetech.fr/algorithmes-gouvernance)
- [Éthique IA : le grand vide juridique](https://www.lemondetech.fr/ethique-ia-droit)
- [Témoignage : Quand l'IA décide de votre carrière](https://www.lemondetech.fr/temoignage-ia-recrutement)

**CONTACT** : Pour partager des informations, contactez-nous à investigation@lemondetech.fr 
(protocole chiffré disponible)