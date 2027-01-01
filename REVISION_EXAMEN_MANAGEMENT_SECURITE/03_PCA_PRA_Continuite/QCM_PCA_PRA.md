# QCM — Plan de continuité d'activité (PCA) et Plan de reprise d'activité (PRA)

> **Consigne :** Pour chaque question, le nombre de bonnes réponses est indiqué entre parenthèses. Sélectionnez la ou les propositions correctes.

---

### Question 1 (1 réponse)
**Quelle est la finalité principale du Plan de Continuité d'Activité (PCA) ?**

A. Restaurer les systèmes informatiques après une panne  
B. Maintenir les activités prioritaires à un niveau de service acceptable pendant et après une perturbation  
C. Empêcher toute interruption des services de l'organisation  
D. Identifier et évaluer les risques informatiques  

---

### Question 2 (1 réponse)
**Le PRA informatique a pour objectif principal de :**

A. Prévenir les cyberattaques  
B. Documenter les responsabilités organisationnelles  
C. Rétablir les services informatiques conformément aux objectifs de reprise définis  
D. Garantir la disponibilité permanente de tous les systèmes  

---

### Question 3 (1 réponse)
**Quelle est la principale différence d'orientation entre le PCA et le PRA ?**

A. Le PCA est technique, le PRA est organisationnel  
B. Le PCA est métier et organisationnel, le PRA est principalement technique  
C. Le PCA concerne uniquement les données, le PRA concerne les processus  
D. Le PCA et le PRA ont la même orientation mais des périmètres différents  

---

### Question 4 (1 réponse)
**Le MTPD (Maximum Tolerable Period of Disruption) correspond à :**

A. Le délai cible pour rétablir un service à un niveau minimal acceptable  
B. La durée au-delà de laquelle les impacts d'une interruption deviennent inacceptables pour l'organisation  
C. La perte temporelle maximale de données que l'organisation peut tolérer  
D. Le temps nécessaire pour restaurer une sauvegarde complète  

---

### Question 5 (1 réponse)
**Quelle relation doit exister entre le RTO et le MTPD ?**

A. RTO = MTPD  
B. RTO > MTPD  
C. RTO < MTPD  
D. Il n'y a pas de relation définie entre ces deux indicateurs  

---

### Question 6 (1 réponse)
**Le RPO (Recovery Point Objective) concerne :**

A. Le délai pour redémarrer les serveurs  
B. Le point dans le temps jusqu'auquel les données doivent être restaurées  
C. La durée maximale tolérable d'interruption  
D. Le nombre d'utilisateurs pouvant accéder au système de secours  

---

### Question 7 (2 réponses)
**Parmi les propositions suivantes, lesquelles sont des résultats attendus d'une BIA ?**

A. Identification des activités prioritaires  
B. Liste des vulnérabilités techniques des serveurs  
C. Détermination des délais critiques (MTPD, RTO, RPO)  
D. Calcul de la probabilité d'occurrence des menaces  

---

### Question 8 (1 réponse)
**La BIA se distingue de l'évaluation des risques principalement parce que :**

A. La BIA est plus technique que l'évaluation des risques  
B. La BIA analyse les conséquences d'une interruption sans nécessairement estimer sa probabilité  
C. L'évaluation des risques est moins importante que la BIA  
D. La BIA remplace l'évaluation des risques dans un SMSI  

---

### Question 9 (1 réponse)
**Une entreprise fixe un MTPD de 6 heures et un RTO de 2 heures pour son traitement de paiements. Quelle affirmation est correcte ?**

A. Le service doit reprendre en exactement 2 heures  
B. La marge de 4 heures entre le RTO et le MTPD permet de gérer des difficultés imprévues lors de la reprise  
C. Le MTPD de 6 heures signifie que l'interruption sera de 6 heures  
D. Le RTO peut être supérieur au MTPD si les contraintes techniques l'exigent  

---

### Question 10 (1 réponse)
**Quel type de sauvegarde copie uniquement les modifications survenues depuis la dernière sauvegarde complète ?**

A. Sauvegarde complète  
B. Sauvegarde incrémentale  
C. Sauvegarde différentielle  
D. Sauvegarde hors ligne  

---

### Question 11 (1 réponse)
**La règle 3-2-1 en matière de sauvegarde recommande :**

A. 3 sauvegardes par jour, 2 par semaine, 1 par mois  
B. 3 copies des données, 2 types de supports, 1 copie hors site  
C. 3 serveurs, 2 sites de secours, 1 plan de reprise  
D. 3 niveaux de sécurité, 2 protocoles de chiffrement, 1 clé de restauration  

---

### Question 12 (2 réponses)
**Quelles sont les caractéristiques de la réplication synchrone ?**

A. Les modifications sont confirmées après validation sur toutes les copies requises  
B. Il existe un décalage possible entre la source et la réplique  
C. Elle peut réduire fortement la perte des écritures confirmées  
D. Elle est moins coûteuse que la réplication asynchrone  

---

### Question 13 (1 réponse)
**Quel est le principal risque de la réplication (synchrone ou asynchrone) ?**

A. Elle est trop lente pour être utilisée en production  
B. Elle peut propager des suppressions, corruptions ou modifications malveillantes  
C. Elle ne fonctionne pas sur des réseaux WAN  
D. Elle empêche toute sauvegarde complémentaire  

---

### Question 14 (1 réponse)
**Un site de secours « tiède » se caractérise par :**

A. Des ressources totalement opérationnelles et prêtes à fonctionner immédiatement  
B. Un espace vide sans aucun équipement préinstallé  
C. Des ressources partiellement préparées nécessitant une activation  
D. Un site identique au site principal fonctionnant en actif-actif  

---

### Question 15 (1 réponse)
**Quelle est la distinction fondamentale entre un failover et un failback ?**

A. Le failover est automatique, le failback est manuel  
B. Le failover bascule vers le secours, le failback revient vers le principal  
C. Le failover concerne les données, le failback concerne les applications  
D. Le failover est testé régulièrement, le failback ne l'est jamais  

---

### Question 16 (1 réponse)
**Dans une architecture actif-passif, que se passe-t-il en cas de défaillance de l'instance principale ?**

A. Les deux instances continuent de fonctionner en parallèle  
B. L'instance de secours est activée ou promue pour prendre le relais  
C. Le service est immédiatement interrompu sans possibilité de reprise  
D. La charge est automatiquement répartie entre toutes les instances  

---

### Question 17 (1 réponse)
**Parmi les événements perturbateurs suivants, lequel est de catégorie « cyber » ?**

A. Inondation d'une salle serveur  
B. Erreur de configuration par un administrateur  
C. Attaque par rançongiciel  
D. Défaillance d'un fournisseur électrique  

---

### Question 18 (1 réponse)
**Un incident qui perturbe temporairement un serveur se distingue d'une crise par :**

A. La crise est toujours d'origine cyber, l'incident est toujours technique  
B. La crise exige une coordination et des décisions exceptionnelles, l'incident est une perturbation ponctuelle  
C. L'incident est plus grave que la crise  
D. Il n'y a pas de distinction formelle entre un incident et une crise  

---

### Question 19 (2 réponses)
**Quelles erreurs sont fréquemment commises lors de la réalisation d'une BIA ?**

A. Confondre le MTPD avec le RTO  
B. Utiliser des échelles qualitatives pour estimer les impacts  
C. Définir les RTO uniquement à partir des capacités techniques existantes  
D. Impliquer les responsables métier dans la validation des priorités  

---

### Question 20 (1 réponse)
**La norme ISO 22301 est la référence centrale pour :**

A. La gestion des risques de sécurité de l'information  
B. Le système de management de la sécurité de l'information (SMSI)  
C. Le système de management de la continuité d'activité (SMCA)  
D. Les recommandations relatives aux contrôles de sécurité  

---

### Question 21 (1 réponse)
**Une entreprise constate que son RTO fixé à 30 minutes ne peut être atteint, car les essais de restauration prennent 3 heures. Quelle est la meilleure réaction ?**

A. Ignorer l'écart car le RTO est un simple objectif indicatif  
B. Améliorer la stratégie de reprise ou réexaminer les objectifs et les risques résiduels avec les responsables métier  
C. Augmenter le MTPD à 4 heures pour absorber l'écart  
D. Supprimer le PRA puisqu'il ne peut pas atteindre ses objectifs  

---

### Question 22 (1 réponse)
**Quel est l'objectif du fonctionnement dégradé ?**

A. Arrêter complètement les services pour protéger les données  
B. Maintenir certaines fonctions à un niveau minimal acceptable sans disposer de toutes les capacités habituelles  
C. Basculer automatiquement vers un site de secours chaud  
D. Restaurer l'intégralité des données à partir d'une sauvegarde complète  

---

### Question 23 (2 réponses)
**Parmi les propositions suivantes, lesquelles constituent des dimensions d'impact d'une interruption ?**

A. Financière  
B. Algorithmique  
C. Réputationnelle  
D. Syntaxique  

---

### Question 24 (1 réponse)
**La gestion des risques et la continuité d'activité sont :**

A. Deux approches identiques portant le même objectif  
B. Deux approches complémentaires : la gestion des risques réduit l'exposition, le PCA/PRA prépare la prise en charge des perturbations  
C. Deux approches contradictoires : l'une empêche l'autre  
D. Deux approches dont seule la gestion des risques est réellement nécessaire  

---

### Question 25 (1 réponse)
**Un RPO de 15 minutes signifie que :**

A. Le service sera rétabli en 15 minutes  
B. Les données des 15 dernières minutes avant l'incident pourraient être perdues  
C. Les sauvegardes sont effectuées toutes les 15 minutes  
D. Le temps de basculement vers le secours est de 15 minutes  

---

### Question 26 (1 réponse)
**Dans l'étude de cas FinanciaPay, avec MTPD = 4 h, RTO cible = 1 h, RPO cible = 5 min et budget = 120 000 $, quelle architecture est retenue ?**

A. S1 — Site froid (30 000 $)  
B. S2 — Site tiède (70 000 $)  
C. S3 — Site chaud avec réplication asynchrone (110 000 $)  
D. S4 — Site chaud avec réplication synchrone (160 000 $)  

---

### Question 27 (1 réponse)
**Pourquoi la réplication asynchrone ne garantit-elle pas, à elle seule, l'absence de perte de transactions confirmées ?**

A. Parce qu'elle est trop coûteuse  
B. Parce que les modifications non encore répliquées au moment de l'incident peuvent être perdues  
C. Parce qu'elle ne fonctionne qu'avec des bases de données relationnelles  
D. Parce qu'elle n'est compatible qu'avec les sites de secours froids  

---

### Question 28 (1 réponse)
**Quel test de continuité consiste à simuler théoriquement un scénario et à discuter des décisions sans exécuter réellement les procédures ?**

A. Test de restauration  
B. Test de basculement contrôlé  
C. Exercice sur table  
D. Simulation de perturbation majeure  

---

### Question 29 (1 réponse)
**Un split-brain dans le contexte d'un basculement est :**

A. Une panne simultanée de tous les serveurs  
B. La création de deux instances principales concurrentes non coordonnées  
C. La perte totale des données de sauvegarde  
D. Un dysfonctionnement du réseau empêchant toute communication  

---

### Question 30 (2 réponses)
**Quelles conditions sont nécessaires pour un retour au nominal (failback) ?**

A. La cause de l'incident est maîtrisée  
B. Le budget annuel a été entièrement consommé  
C. Les données sont réconciliées et cohérentes  
D. Le RSSI a démissionné  

---

### Question 31 (1 réponse)
**Qu'est-ce qui distingue principalement une sauvegarde incrémentale d'une sauvegarde différentielle ?**

A. L'incrémentale copie les modifications depuis la dernière sauvegarde pertinente ; la différentielle copie depuis la dernière sauvegarde complète  
B. L'incrémentale est plus volumineuse que la différentielle  
C. La différentielle ne peut être utilisée qu'avec un site de secours chaud  
D. L'incrémentale ne permet pas la restauration des données  

---

### Question 32 (1 réponse)
**Dans la démarche de réalisation d'une BIA, quelle étape consiste à confronter les objectifs métier et les capacités techniques pour arbitrer les priorités ?**

A. Définir le périmètre  
B. Identifier les impacts  
C. Valider les résultats  
D. Recueillir les informations  

---

### Question 33 (1 réponse)
**Parmi les dépendances critiques suivantes, laquelle est de nature « externe » ?**

A. Le serveur de base de données  
B. Le personnel compétent en administration système  
C. Un prestataire de maintenance disposant d'un accès distant  
D. La procédure de gestion des inscriptions  

---

### Question 34 (1 réponse)
**Un plan documenté ne démontre pas à lui seul que les objectifs de continuité seront atteints. Quelle activité est indispensable pour le vérifier ?**

A. La rédaction d'une nouvelle PSSI  
B. L'exécution régulière de tests et d'exercices  
C. L'augmentation du budget de sécurité  
D. La certification ISO 27001  

---

### Question 35 (1 réponse)
**Quel est l'enjeu principal de l'analyse des dépendances dans le cadre d'une BIA ?**

A. Calculer le coût total de possession des serveurs  
B. Identifier les ressources qui doivent être disponibles pour assurer le fonctionnement ou la reprise d'une activité  
C. Déterminer le nombre d'employés nécessaires à chaque activité  
D. Comparer les prix des différents fournisseurs de services cloud  

---

### Question 36 (1 réponse)
**La continuité d'activité signifie-t-elle une disponibilité permanente de tous les services ?**

A. Oui, la continuité exige que tous les services restent disponibles en permanence  
B. Non, la continuité vise un niveau de service acceptable pour les activités prioritaires, pas nécessairement le niveau nominal  
C. Oui, mais uniquement pendant les heures ouvrables  
D. Non, la continuité ne concerne que les systèmes informatiques  

---

### Question 37 (2 réponses)
**Quelles propositions sont correctes concernant le mode de fonctionnement dégradé ?**

A. Il doit préserver les exigences essentielles de sécurité et d'intégrité  
B. Il autorise l'abandon de toutes les mesures de sécurité pour accélérer la reprise  
C. Il peut impliquer une limitation temporaire des fonctions non essentielles  
D. Il est interdit par la norme ISO 22301  

---

### Question 38 (1 réponse)
**Un indicateur montre que le temps de reprise mesuré lors d'un test est supérieur au RTO fixé. Quelle est l'interprétation correcte ?**

A. Le test est invalide et doit être ignoré  
B. Il existe un écart entre l'objectif de reprise et la capacité effective, nécessitant des actions correctives  
C. Le RTO doit être automatiquement augmenté au niveau mesuré  
D. Le MTPD doit être réduit pour compenser  
