# Fiche de cours approfondie — Plan de continuité d'activité (PCA) et Plan de reprise d'activité (PRA)

## 1. Pourquoi assurer la continuité d'activité ?

### Contexte

Les organisations dépendent de ressources humaines, techniques, informationnelles et matérielles pour assurer leurs activités. Une perturbation peut interrompre les services essentiels et entraîner des conséquences importantes.

### Conséquences possibles d'une perturbation

- Interruption de services essentiels
- Pertes financières et opérationnelles
- Atteinte à la réputation
- Non-respect d'engagements contractuels
- Risques pour la sécurité des personnes

### Enjeu fondamental

Préparer l'organisation à poursuivre ses activités prioritaires malgré une perturbation. La continuité d'activité ne signifie pas nécessairement une disponibilité permanente de tous les services.

---

## 2. Définitions fondamentales

### Continuité d'activité

La continuité d'activité est la **capacité d'une organisation à poursuivre la fourniture de produits et de services à des niveaux acceptables prédéfinis après une perturbation**.

### Plan de continuité d'activité (PCA)

Le PCA regroupe les **procédures et les informations documentées** permettant à une organisation de répondre à une perturbation, de poursuivre ses activités prioritaires et d'organiser leur rétablissement.

**Contenu habituel d'un PCA :**
- Activités prioritaires à maintenir
- Ressources humaines et matérielles nécessaires
- Solutions alternatives de fonctionnement
- Responsabilités des acteurs
- Critères d'activation et de désactivation
- Modalités de communication et de coordination

**Objectif :** Maintenir les activités prioritaires à un niveau de service acceptable.

### Plan de reprise d'activité (PRA)

Dans le contexte informatique, le PRA décrit les **moyens et les procédures nécessaires pour restaurer les systèmes, les applications, les données et les infrastructures** après une interruption.

**Exemples d'actions de reprise :**
- Restaurer une base de données
- Redémarrer les applications critiques
- Basculer vers un environnement de secours
- Reconstruire un serveur compromis
- Vérifier l'intégrité des données restaurées
- Valider le retour au fonctionnement attendu

**Objectif :** Rétablir les services informatiques conformément aux objectifs de reprise définis.

---

## 3. PCA et PRA : différences fondamentales

| Critère | PCA | PRA informatique |
|---|---|---|
| **Finalité** | Maintenir les activités prioritaires | Rétablir les services informatiques interrompus |
| **Orientation** | Métier et organisationnelle | Principalement technique |
| **Périmètre** | Processus, personnel, locaux, fournisseurs et SI | Applications, données, réseaux et infrastructures |
| **Approche** | Fonctionnement alternatif ou dégradé | Restauration, reconstruction ou basculement |
| **Résultat attendu** | Activités essentielles assurées à un niveau acceptable | Services numériques rétablis selon objectifs fixés |
| **Exemple** | Continuer les inscriptions par une procédure temporaire | Restaurer la plateforme d'inscription |

**Relation :** Le PRA informatique constitue un dispositif de soutien au PCA lorsque les activités dépendent des systèmes numériques.

---

## 4. Continuité, reprise et résilience

| Concept | Définition |
|---|---|
| **Continuité** | Capacité à maintenir les activités prioritaires à un niveau acceptable malgré une perturbation |
| **Reprise** | Processus permettant de rétablir les capacités, les ressources et les services interrompus après une perturbation |
| **Résilience** | Capacité à anticiper les perturbations, à y répondre, à s'y adapter et à préserver ou rétablir les fonctions essentielles |

**Distinction clé :** La continuité et la reprise contribuent à la résilience, qui couvre également l'anticipation et l'adaptation.

---

## 5. Événements perturbateurs et interruptions

### Définition

Un événement perturbateur est un événement susceptible d'affecter le fonctionnement normal d'une organisation ou la fourniture de ses services.

### Principales catégories

| Catégorie | Exemples |
|---|---|
| **Techniques** | Panne matérielle, défaillance réseau |
| **Cyber** | Rançongiciel, attaque DDoS |
| **Physiques** | Incendie, inondation, coupure électrique |
| **Humaines** | Erreur de configuration, indisponibilité de personnel essentiel |
| **Externes** | Défaillance d'un fournisseur critique |

**Observation :** Un même événement peut perturber plusieurs activités interdépendantes. On parle d'**effet de cascade**.

### Incident, sinistre et crise

| Notion | Signification | Exemple |
|---|---|---|
| **Incident** | Événement qui perturbe ou menace un service | Indisponibilité temporaire d'un serveur |
| **Sinistre** | Événement provoquant des dommages ou une interruption importante | Incendie d'une salle informatique |
| **Crise** | Situation grave exigeant une coordination et des décisions exceptionnelles | Cyberattaque paralysant plusieurs services essentiels |

**Précision :** Un incident ne devient pas nécessairement une crise. L'activation du PCA ou du PRA dépend de critères prédéfinis, notamment la gravité et les conséquences de l'interruption.

---

## 6. Principes d'une démarche de continuité

La démarche de continuité s'articule autour de **six principes** :

1. **Comprendre le contexte :** identifier les activités, les ressources et les parties prenantes
2. **Analyser les impacts :** déterminer les conséquences des interruptions
3. **Évaluer les risques :** examiner les événements perturbateurs et les vulnérabilités
4. **Définir les stratégies :** choisir les solutions de continuité et de reprise
5. **Élaborer les plans :** documenter les procédures et les responsabilités
6. **Tester et améliorer :** exercer les plans, vérifier leur efficacité et les actualiser

---

## 7. Gestion des risques et continuité d'activité

| Dimension | Approche |
|---|---|
| **Gestion des risques** | Identifier et apprécier les risques afin de décider des mesures : les réduire, les éviter, les partager ou les accepter |
| **Continuité d'activité** | Préparer les moyens nécessaires pour maintenir les activités prioritaires lorsque les perturbations surviennent malgré les mesures de prévention |

**Relation :** La gestion des risques cherche à réduire l'exposition aux perturbations ; le PCA/PRA prépare leur prise en charge.

**Exemple — Indisponibilité réseau :**
- **Avant (Prévention) :** maintenance et sécurisation
- **Perturbation (Continuité) :** liaison alternative
- **Après (Reprise) :** restauration de la liaison principale

---

## 8. Références normatives du PCA/PRA

| Référence | Objet principal |
|---|---|
| **ISO 22301** | Exigences relatives au système de management de la continuité d'activité (SMCA). **Référence centrale.** |
| **ISO 22313** | Recommandations pour l'application des principes de management de la continuité |
| **ISO/IEC 27031** | Préparation des technologies de l'information et de la communication à la continuité d'activité |
| **ISO/IEC 27001** | Exigences relatives au système de management de la sécurité de l'information (SMSI) |
| **ISO/IEC 27005** | Recommandations pour la gestion des risques de sécurité de l'information |

---

## 9. Analyse d'impact sur l'activité (BIA)

### Définition

L'analyse d'impact sur l'activité (Business Impact Analysis, **BIA**) est un processus permettant d'analyser les conséquences d'une perturbation sur les activités d'une organisation au cours du temps.

### Principaux résultats de la BIA

- Identification des **activités prioritaires**
- Évaluation des **impacts d'une interruption**
- Détermination des **délais critiques** (MTPD, RTO, RPO)
- Identification des **ressources et dépendances nécessaires**
- Définition des **besoins de continuité et de reprise**

**Finalité :** Fournir une base justifiée pour choisir les stratégies de continuité et de reprise.

### BIA vs évaluation des risques

| Critère | BIA | Évaluation des risques |
|---|---|---|
| **Question centrale** | Quelles conséquences aurait une interruption ? | Quels événements peuvent survenir et avec quels risques ? |
| **Objet** | Activités, impacts, durée et dépendances | Menaces, scénarios, vraisemblance et conséquences |
| **Résultat** | Priorités et exigences de continuité | Niveaux de risque et décisions de traitement |
| **Utilisation** | Définition des besoins de continuité et de reprise | Sélection des mesures de maîtrise des risques |

**Distinction essentielle :** La BIA analyse les conséquences d'une interruption, sans nécessiter d'estimer sa probabilité. Elle complète l'évaluation des risques, mais ne la remplace pas.

### Critères pour identifier les activités prioritaires

- Importance pour la mission de l'organisation
- Obligations légales ou contractuelles
- Conséquences financières
- Effets sur les clients et les partenaires
- Santé et sécurité des personnes
- Dépendances avec d'autres activités

**Précision :** Une activité prioritaire n'est pas nécessairement celle qui génère le plus de revenus : la sécurité des personnes ou une obligation réglementaire peut être déterminante.

### Dimensions des impacts d'une interruption

| Dimension | Conséquences possibles |
|---|---|
| **Financière** | Perte de revenus, pénalités, coûts supplémentaires |
| **Opérationnelle** | Arrêt de production, retards et accumulation des demandes |
| **Juridique** | Non-respect d'obligations légales ou contractuelles |
| **Réputationnelle** | Perte de confiance des clients et des partenaires |
| **Humaine** | Atteinte à la santé ou à la sécurité des personnes |
| **Informationnelle** | Indisponibilité ou perte de données nécessaires aux activités |

**Point important :** Les impacts peuvent être quantitatifs ou qualitatifs et plusieurs dimensions peuvent être affectées simultanément.

### Évolution des impacts dans le temps

Les conséquences d'une interruption dépendent notamment de sa durée. Une activité peut supporter une interruption courte, mais devenir critique si celle-ci se prolonge.

**Exemple — Traitement des paiements :**

| Durée | Conséquences possibles |
|---|---|
| 15 minutes | Retards limités |
| 1 heure | Accumulation de transactions non traitées |
| 4 heures | Perturbation importante des commerçants |
| 12 heures | Conséquences potentiellement inacceptables |

---

## 10. Dépendances critiques

Une activité dépend de ressources qui doivent être disponibles pour assurer son fonctionnement ou permettre sa reprise.

### Principales catégories de dépendances

| Catégorie | Exemples |
|---|---|
| **Humaines** | Personnel et compétences essentielles |
| **Technologiques** | Applications, réseaux, serveurs et données |
| **Matérielles** | Locaux, équipements et alimentation électrique |
| **Externes** | Fournisseurs, prestataires et partenaires |
| **Organisationnelles** | Procédures et activités interdépendantes |

**Conséquence :** La reprise d'une application ne suffit pas si une ressource indispensable à son exploitation reste indisponible.

---

## 11. MTPD, RTO et RPO

### MTPD — Durée maximale tolérable (Maximum Tolerable Period of Disruption)

Le MTPD est la **durée au-delà de laquelle les impacts d'une interruption deviennent inacceptables** pour l'organisation.

- Le MTPD exprime une **limite d'acceptabilité métier**, et non la durée réelle nécessaire pour restaurer un système.
- Il est déterminé par les responsables métier.

### RTO — Objectif de délai de reprise (Recovery Time Objective)

Le RTO est le **délai cible après une perturbation dans lequel une activité, un produit, un service ou une ressource doit être repris à un niveau minimal acceptable**.

- Le RTO est un **objectif de reprise**, non une garantie.
- **Relation fondamentale : RTO < MTPD**
- Cette marge permet de gérer des difficultés imprévues pendant les opérations de reprise.

### RPO — Objectif de point de reprise (Recovery Point Objective)

Le RPO désigne le **point dans le temps jusqu'auquel les données doivent être restaurées** après une interruption. Il exprime la **perte temporelle maximale de données** que l'organisation prévoit de pouvoir tolérer.

- Le RPO concerne les **données** ; le RTO concerne le **délai de reprise**.
- Un RPO de 15 minutes ne signifie pas que le service sera rétabli en 15 minutes.

### Tableau comparatif MTPD / RTO / RPO

| Indicateur | Question principale | Signification |
|---|---|---|
| **MTPD** | Jusqu'à quand l'interruption reste-t-elle tolérable ? | Limite d'acceptabilité métier |
| **RTO** | Dans quel délai faut-il reprendre l'activité ? | Objectif de délai de reprise |
| **RPO** | Jusqu'à quel point antérieur peut-on restaurer les données ? | Objectif de point de reprise et perte temporelle admissible |

**Exemple :** Pour une activité donnée : **MTPD = 6 h, RTO = 2 h, RPO = 15 min**. Les trois valeurs répondent à trois besoins distincts.

### Objectifs métier et faisabilité technique

Deux questions complémentaires :
- **Besoin métier :** dans quel délai et avec quelle perte de données l'activité doit-elle reprendre ?
- **Capacité technique :** les infrastructures, sauvegardes, équipes et procédures permettent-elles d'atteindre ces objectifs ?

Si un écart existe entre l'objectif et la capacité démontrée, l'organisation doit améliorer sa stratégie de reprise ou réexaminer les objectifs et les risques résiduels.

### Erreurs fréquentes dans une BIA

- Définir les RTO uniquement à partir des capacités techniques existantes
- Confondre le MTPD avec le RTO
- Assimiler le RPO au délai de restauration du service
- Négliger les dépendances entre activités et fournisseurs
- Considérer uniquement les pertes financières
- Définir les priorités sans validation des responsables métier

---

## 12. Stratégies de continuité et de reprise

### Principales familles de stratégies

| Famille | Principe |
|---|---|
| **Prévention et robustesse** | Réduire la probabilité ou les conséquences des défaillances |
| **Redondance** | Disposer de composants ou de ressources alternatifs |
| **Sauvegarde et restauration** | Conserver des copies récupérables des données et configurations |
| **Réplication** | Maintenir des copies synchronisées ou quasi synchronisées |
| **Basculement** | Transférer le service vers un environnement de secours |
| **Fonctionnement dégradé** | Maintenir un niveau minimal acceptable de service |

**Point important :** Ces stratégies sont complémentaires ; une organisation peut combiner plusieurs mécanismes pour une même activité.

### Prévention et robustesse

**Objectif :** Réduire l'exposition aux défaillances et limiter leur propagation avant qu'une interruption majeure ne survienne.

Exemples de mesures : maintenance préventive, surveillance des capacités, gestion des correctifs, segmentation réseau, protection électrique et environnementale, diversification des dépendances critiques.

**Limite :** La prévention diminue certains risques, mais ne supprime pas le besoin de prévoir la continuité et la reprise.

### Redondance

**Définition :** Prévoir des ressources supplémentaires ou alternatives capables de soutenir un service lorsqu'un composant devient indisponible.

**Exemples :** Deux alimentations électriques indépendantes, plusieurs liens réseau, serveurs applicatifs redondants, infrastructure de secours sur un autre site.

**Attention :** Une redondance mal conçue peut conserver des points uniques de défaillance ou des dépendances communes.

### Architectures actif-actif et actif-passif

| Critère | Actif-actif | Actif-passif |
|---|---|---|
| **Fonctionnement** | Plusieurs instances participent au service | Une instance principale fonctionne ; une autre attend ou reste prête |
| **Basculement** | Répartition ou retrait des instances défaillantes | Activation ou promotion de l'instance de secours |
| **Avantage** | Répartition de charge et tolérance à certaines pannes | Architecture parfois plus simple à exploiter |
| **Limite** | Cohérence et coordination potentiellement complexes | Délai de détection, de basculement et de validation |

**Précision :** Aucune de ces architectures ne garantit à elle seule un RTO ou un RPO donné. Les résultats dépendent de la conception, des dépendances et des tests.

### Sauvegardes

**Définition :** Une sauvegarde est une copie de données ou de configurations conservée afin de permettre leur récupération après un incident.

**Principales modalités :**

| Type | Description |
|---|---|
| **Complète** | Copie de l'ensemble des données sélectionnées |
| **Incrémentale** | Copie des modifications depuis la dernière sauvegarde pertinente |
| **Différentielle** | Copie des modifications depuis la dernière sauvegarde complète |
| **Hors ligne ou isolée** | Copie protégée contre certaines compromissions du système principal |

**Règle 3-2-1 :**
- **3** copies des données (comptant l'original)
- **2** types de supports ou de technologies de stockage
- **1** copie hors site

**Important :** Une sauvegarde n'est utile que si elle est récupérable, cohérente et régulièrement testée. La règle 3-2-1 est une recommandation de conception, pas une garantie d'atteinte des objectifs RTO et RPO.

### Réplication synchrone et asynchrone

| Critère | Synchrone | Asynchrone |
|---|---|---|
| **Principe** | Confirmation après validation sur toutes les copies requises | Propagation des modifications avec un décalage possible |
| **Perte de données** | Peut réduire fortement la perte des écritures confirmées | Les modifications non répliquées peuvent être perdues |
| **Contraintes** | Latence, disponibilité et coût de coordination | Retard de réplication et risque de divergence |
| **Usage** | Services nécessitant une forte cohérence | Secours distant et tolérance à un certain décalage |

**Attention :** La réplication peut propager des suppressions, des corruptions ou des modifications malveillantes. Elle ne remplace donc pas des sauvegardes indépendantes.

### Sites de secours : froid, tiède et chaud

| Critère | Froid | Tiède | Chaud |
|---|---|---|---|
| **Préparation** | Ressources à installer ou à configurer | Ressources partiellement préparées | Ressources largement opérationnelles |
| **Reprise** | Généralement plus longue | Intermédiaire | Potentiellement rapide |
| **Coût** | Souvent plus faible | Intermédiaire | Souvent plus élevé |
| **Limite** | Déploiement et restauration | Activation et synchronisation | Complexité et dépendances |

**Précision :** Ces catégories sont indicatives. Le délai réel dépend notamment de l'architecture, des données, des équipes et des procédures.

---

## 13. Basculement et retour au nominal

### Basculement (Failover)

Le basculement est le transfert du fonctionnement d'un service vers une ressource ou un environnement alternatif après une défaillance ou une décision d'exploitation.

**Étapes possibles :**
1. Détecter et qualifier la défaillance
2. Vérifier l'état du système de secours
3. Éviter les écritures concurrentes non maîtrisées
4. Activer ou promouvoir l'environnement de secours
5. Rediriger les utilisateurs ou les flux
6. Vérifier le service avant validation métier

**Risque majeur :** Un basculement non maîtrisé peut créer deux instances principales concurrentes (split-brain).

### Retour au nominal (Failback)

Le failback consiste à revenir vers l'environnement principal après sa remise en état.

**Conditions du retour au nominal :**
- Cause de l'incident maîtrisée
- Infrastructure principale vérifiée
- Données réconciliées et cohérentes
- Procédure de retour préparée
- Validation technique et métier

**Précaution :** Le retour au nominal peut lui-même introduire une interruption : il doit être planifié et testé.

---

## 14. Fonctionnement dégradé

### Principe

Maintenir certaines fonctions à un niveau minimal acceptable, sans nécessairement disposer de toutes les capacités habituelles.

### Exemples

- Limitation temporaire des fonctions non essentielles
- Traitement différé de certaines demandes
- Utilisation d'un canal alternatif
- Réduction contrôlée du volume ou de la fréquence des traitements
- Exécution manuelle de certaines opérations lorsque cela reste sûr et réalisable

**Condition :** Le mode dégradé doit préserver les exigences essentielles de sécurité, d'intégrité et de conformité.

---

## 15. Choix d'une stratégie selon le RTO et le RPO

| Besoin | Stratégies à examiner |
|---|---|
| **RTO court** | Secours préconfiguré, automatisation contrôlée, basculement rapide |
| **RPO court** | Réplication adaptée, journalisation transactionnelle, mécanismes de cohérence |
| **Protection contre corruption** | Sauvegardes indépendantes, versions historiques, copies isolées ou immuables |
| **Budget limité** | Priorisation des services, secours mutualisé, restauration planifiée |

**Principe de décision :** La stratégie retenue doit satisfaire les exigences métier tout en tenant compte des coûts, des dépendances et des risques résiduels. Son efficacité doit être démontrée par des tests.

---

## 16. Documentation des procédures de reprise

### Éléments d'une procédure de reprise

1. Conditions de déclenchement
2. Responsables et contacts
3. Prérequis techniques
4. Ordre des opérations
5. Vérifications de sécurité et d'intégrité
6. Critères de validation de la reprise
7. Modalités de communication
8. Procédure de retour au nominal

---

## 17. Tests des stratégies de continuité et de reprise

### Pourquoi tester ?

Un plan documenté ne démontre pas à lui seul que les objectifs de continuité seront atteints. Les tests permettent de mesurer les délais de reprise, la cohérence des données, la qualité de la coordination et les écarts aux objectifs.

### Modalités possibles

| Type de test | Description |
|---|---|
| **Relecture et revue** | Vérification de la documentation et des procédures |
| **Exercice sur table** | Simulation théorique d'un scénario, discussion des décisions |
| **Test de restauration** | Restauration effective de sauvegardes |
| **Test de basculement contrôlé** | Basculement réel vers l'environnement de secours |
| **Simulation de perturbation majeure** | Exercice impliquant les équipes métier et techniques |

### Évaluation de l'efficacité d'une stratégie

| Indicateur | Interprétation |
|---|---|
| Temps de reprise mesuré | Comparaison avec le RTO fixé |
| Point de restauration obtenu | Vérification de la conformité au RPO |
| Intégrité des données | Détection d'erreurs, de pertes ou de doublons |
| Fonctions restaurées | Vérification du niveau minimal acceptable |
| Écarts de procédure | Identification des difficultés et des actions correctives |

**Point de vigilance :** Un test réussi dans un scénario donné ne garantit pas le succès dans toutes les situations réelles. Les scénarios doivent être diversifiés et régulièrement réévalués.

---

## 18. Limites et compromis des stratégies

### Contraintes de conception

- Coût des infrastructures et des ressources de secours
- Complexité de synchronisation des données distribuées
- Dépendances communes entre système principal et secours
- Propagation possible des erreurs et compromissions
- Disponibilité des équipes et des fournisseurs
- Difficulté de reproduire certains scénarios lors des tests

**Message clé :** La meilleure stratégie n'est pas nécessairement la plus rapide ou la plus coûteuse. Elle doit être adaptée aux besoins métier et aux risques.

---

## 19. Étude de cas — FinanciaPay (synthèse pédagogique)

FinanciaPay traite des paiements électroniques pour 2 000 commerçants. Quatre composants : passerelle de paiement, moteur de traitement, base transactionnelle, service de notification.

### Exigences BIA :
- **MTPD :** 4 heures
- **RTO cible :** 1 heure
- **RPO cible :** 5 minutes
- **Intégrité :** aucune transaction confirmée ne doit être définitivement perdue
- **Budget maximal :** 120 000 $

### Architectures candidates :

| Option | Architecture | Reprise | Perte | Coût |
|---|---|---|---|---|
| S1 | Site froid + sauvegardes quotidiennes | 8 h | 24 h | 30 000 |
| S2 | Site tiède + sauvegardes fréquentes | 2 h | 15 min | 70 000 |
| S3 | Site chaud + réplication asynchrone | 30 min | 5 min | 110 000 |
| S4 | Site chaud + réplication synchrone | 20 min | 0 min* | 160 000 |

### Sélection multicritère :

Seule **S3** respecte simultanément les trois contraintes (RTO ≤ 1 h, RPO ≤ 5 min, Budget ≤ 120 000 $). Cependant, la réplication asynchrone ne garantit pas l'absence de perte de transactions confirmées. Des mécanismes complémentaires sont nécessaires : sauvegardes indépendantes, journalisation transactionnelle, copies isolées, vérification d'intégrité avant remise en service.

---

## 20. Synthèse générale

- Le **PCA** organise le maintien des activités prioritaires
- Le **PRA informatique** organise le rétablissement des services numériques
- La **résilience** inclut la robustesse, l'adaptation et la récupération
- La **gestion des risques** et la **continuité** sont complémentaires
- Les plans doivent être **documentés, testés et actualisés**
- Le **MTPD** est une limite métier ; le **RTO** est un objectif de reprise ; le **RPO** est un objectif de restauration des données
- Une stratégie de continuité et de reprise doit être évaluée sur sa capacité à rétablir un service **disponible, cohérent et fiable**, et non uniquement sur sa rapidité
- Les environnements **IoT** présentent des contraintes particulières de continuité (hétérogénéité, dépendances distribuées, contraintes d'énergie)
