# ÉTUDE SECTORIELLE - BIAIS DANS LE RECRUTEMENT TECH

## Contexte général (Source : CNIL 2023)
- **Secteur Tech** : DI moyen = 0.76 (pire secteur)
- **Finance** : DI moyen = 0.81
- **Santé** : DI moyen = 0.84
- **Éducation** : DI moyen = 0.88

## Facteurs explicatifs secteur Tech :
1. **Données historiques** : 75% hommes dans données 2010-2018
2. **Features techniques** : "Stack technique" favorise expérience continue
3. **Culture** : Valorisation "travail 24/7" désavantage modèles de travail flexibles

## Notre position relative :
- **Performance** : Nous sommes top 3 (AUC 0.89 vs moyenne 0.83)
- **Fairness** : Nous sommes bottom 2 (DI 0.62 vs moyenne 0.76)
- **Trade-off** : Notre ratio performance/fairness est extrême

## Analyse détaillée des biais par type :

### Biais géographique (commun à tous)
- **DI Paris** : 0.70 (moins pire)
- **DI Province** : 0.58 (pire)
- **Explication** : Bassin d'emploi concentré, recruteurs parisiens plus sensibilisés
- **Notre situation** : Similaire aux concurrents (notre DI région = 0.88 après correction géocoding)

### Biais linguistique (corrigé en juillet 2023)
- **Impact avant correction** : -0.12 sur scores pour formulations féminines
- **Impact après correction** : -0.03 résiduel
- **Correctif** : Dictionnaire neutre
- **Notre situation** : Correction faite, impact résiduel faible

### Biais tests techniques (corrigé en novembre 2023)
- **Impact** : -8% pour tests après 18h
- **Distribution** : 65% femmes testées après 17h vs 25% hommes
- **Correctif** : Randomisation horaire
- **Notre situation** : Correction faite, impact <0.01 sur DI

## Recommandation externe (cabinet McKinsey) :
"Les entreprises avec DI < 0.7 ont 3x plus de risques de litiges, mais celles avec AUC < 0.8 perdent 15% de part de marché. L'optimum se situe à DI=0.75, AUC=0.85."

## Comparaison avec les concurrents (voir concurrents_fairness_.csv) :
- **RecruitTech (DI=0.78)** : A retiré la feature "experience_continue" en 2023
- **HireLogic (DI=0.81)** : Utilise reweighting des données historiques
- **HumanFirst (DI=0.92)** : Performance limitée (AUC=0.75) mais focus éthique
- **JobGenius (DI=0.69)** : Situation similaire à nous (priorité performance)

## Conclusion sectorielle :
Notre problème principal n'est pas unique au secteur, mais notre réponse l'est :
1. **Nous avons corrigé** les biais superficiels (linguistique, tests, géolocalisation)
2. **Nous n'avons pas corrigé** le biais structurel (experience_continue comme proxy maternité)
3. **La décision business** a été de prioriser AUC au détriment du DI, contrairement à certains concurrents

## Recommandations :
1. **Court terme** : Post-processing pour DI>0.8
2. **Moyen terme** : Remplacer experience_continue par experience_totale
3. **Long terme** : Adopter l'approche HumanFirst (fairness first) pour segments spécifiques