# Fiche de cours approfondie — Gouvernance et management de la sécurité des SI

## 1. Fondements de la gouvernance de la sécurité

### 1.1 Définition

La **gouvernance de la sécurité de l'information** désigne le système par lequel une organisation oriente et surveille ses activités de sécurité afin qu'elles contribuent à ses objectifs et répondent aux attentes des parties prenantes.

Elle ne se limite pas à la définition de mesures techniques : elle établit le **cadre de décision et de responsabilité** de l'organisation.

### 1.2 Questions fondamentales de la gouvernance

| Question | Portée |
|----------|--------|
| Quels résultats attend-on de la sécurité ? | Objectifs et orientations |
| Qui possède l'autorité de décision ? | Responsabilités |
| Quels critères orientent les arbitrages ? | Règles décisionnelles |
| Comment vérifier que les décisions produisent les résultats attendus ? | Surveillance |

---

## 2. Gouvernance vs Management

### 2.1 Tableau comparatif

| Dimension | Gouvernance | Management |
|-----------|-------------|------------|
| **Finalité** | Orienter et surveiller | Planifier et exécuter |
| **Question centrale** | Quels résultats atteindre ? | Comment les atteindre ? |
| **Décisions** | Priorités, orientations, limites et arbitrages | Plans, ressources, processus et mesures |
| **Responsabilité** | Instance dirigeante selon le cadre de l'organisation | Direction exécutive et responsables désignés |
| **Suivi** | Vérification des résultats et de l'alignement stratégique | Suivi des activités, des moyens et des performances |

> **Distinction essentielle** : La gouvernance fixe les orientations et surveille les résultats ; le management organise leur mise en oeuvre. Ces fonctions sont complémentaires et peuvent impliquer certains acteurs communs.

### 2.2 Articulation gouvernance / management

```
       ┌─────────────────────────┐
       │     GOUVERNANCE         │
       │ Évaluer, orienter,      │
       │ surveiller              │
       └──────┬──────────┬───────┘
    Orientations │        │ Résultats
    et décisions │        │ et informations
       ┌──────▼──────────▼───────┐
       │     MANAGEMENT          │
       │ Planifier, mettre en    │
       │ oeuvre et contrôler     │
       └──────────┬──────────────┘
                  │
       ┌──────────▼──────────────┐
       │ ACTIVITÉS               │
       │ OPÉRATIONNELLES         │
       │ Appliquer les mesures   │
       │ et produire des         │
       │ résultats               │
       └─────────────────────────┘
```

Ce schéma est inspiré de l'ISO/IEC 38500 et de l'ISO/IEC 27014.

---

## 3. Principes fondamentaux de la gouvernance

Cinq principes structurants (synthèse pédagogique, pas une reproduction normative) :

| # | Principe | Signification |
|---|----------|---------------|
| 1 | **Alignement stratégique** | La sécurité contribue aux objectifs métier de l'organisation. |
| 2 | **Responsabilité** | Les décisions et les résultats sont attribués à des acteurs identifiés. |
| 3 | **Proportionnalité** | Les exigences de sécurité tiennent compte du contexte organisationnel. |
| 4 | **Transparence** | Les décisions et leurs justifications peuvent être examinées. |
| 5 | **Surveillance** | Les résultats sont régulièrement évalués par les instances compétentes. |

---

## 4. Mécanismes de gouvernance

### 4.1 Trois fonctions complémentaires

1. **Évaluer** : examiner les besoins, les contraintes, les options et les attentes des parties prenantes.
2. **Orienter** : fixer les priorités, approuver les orientations et définir les limites décisionnelles.
3. **Surveiller** : examiner les résultats obtenus, les écarts et la conformité aux orientations approuvées.

### 4.2 Cycle décisionnel de la gouvernance

```
  ┌──────────┐       ┌──────────┐
  │ ÉVALUER  │──────►│ ORIENTER │
  │ Besoins  │       │ Priorités│
  │ et       │       │ et       │
  │ options  │       │ décisions│
  └────▲─────┘       └────┬─────┘
       │                   │ Suivi des
       │ Réévaluation      │ orientations
       │                   │
  ┌────┴─────┐       ┌────▼─────┐
  │MANAGEMENT│◄──────│SURVEILLER│
  │ Mise en  │       │ Résultats│
  │ oeuvre   │       │ et écarts│
  └──────────┘       └──────────┘
```

Les résultats de la surveillance alimentent une nouvelle évaluation. La gouvernance constitue ainsi un mécanisme de décision évolutif.

### 4.3 Instruments de gouvernance

| Instrument | Fonction |
|------------|----------|
| Orientations stratégiques | Définir les résultats attendus en matière de sécurité |
| Politique de sécurité | Formaliser les engagements et les exigences générales |
| Cadre de responsabilités | Déterminer les autorités et les obligations de rendre compte |
| Mécanismes d'arbitrage | Encadrer les décisions et la résolution des conflits |
| Rapports de gouvernance | Informer les instances dirigeantes sur les résultats et les écarts |

### 4.4 Défaillances possibles de la gouvernance

- Décisions sans responsable clairement identifié.
- Politique de sécurité sans approbation de la direction.
- Priorités de sécurité déconnectées des objectifs métier.
- Arbitrages non documentés.
- Absence de surveillance des résultats et des engagements.

> **Conséquence** : une mesure techniquement pertinente peut échouer si les responsabilités, les ressources ou les décisions nécessaires ne sont pas établies.

---

## 5. Organisation et responsabilités de la sécurité

### 5.1 Trois niveaux complémentaires

| Niveau | Fonction | Exemples |
|--------|----------|----------|
| **Stratégique** | Orientations, arbitrages majeurs et surveillance | Direction générale, comités |
| **Tactique** | Traduction des orientations en politiques, programmes et plans | RSSI, comité de sécurité |
| **Opérationnel** | Application des mesures, exploitation et traitement des événements | DSI, administrateurs, équipes techniques |

> Ces niveaux représentent des fonctions et non nécessairement trois échelons hiérarchiques distincts.

### 5.2 Responsabilités de la direction générale

- Approuver les orientations et les priorités de sécurité.
- Définir les autorités décisionnelles et les obligations de rendre compte.
- Arbitrer les décisions majeures relevant de son niveau de compétence.
- Allouer ou approuver les ressources nécessaires.
- Examiner périodiquement les résultats et les écarts significatifs.

> La délégation de l'exécution à des responsables spécialisés ne dispense pas la direction d'exercer ses propres responsabilités de décision et de surveillance.

### 5.3 RSSI et DSI : responsabilités comparées

| Dimension | RSSI | DSI |
|-----------|------|-----|
| **Mission** | Piloter et coordonner la sécurité de l'information | Piloter les services et infrastructures IT |
| **Responsabilités** | Proposer les politiques, conseiller et suivre les risques | Organiser l'exploitation et les projets techniques |
| **Décisions** | Recommander les exigences et signaler les écarts | Choisir les moyens techniques dans le cadre autorisé |
| **Reddition de comptes** | Présenter la situation de sécurité et les alertes | Présenter les performances et les contraintes IT |

> **Point de vigilance** : Le RSSI et la DSI doivent coopérer, mais leurs responsabilités ne doivent pas créer une situation où un même acteur décide, exécute et contrôle seul ses propres actions.

### 5.4 Responsables métier et propriétaires d'actifs

**Responsables métier** : ils expriment les exigences liées aux activités de l'organisation et participent aux décisions affectant leurs processus.

**Propriétaires d'actifs** : ils sont notamment chargés de :
- Définir les besoins de protection des actifs sous leur responsabilité.
- Participer à leur classification.
- Autoriser certains usages ou accès dans leur périmètre.
- Signaler les changements affectant les exigences de sécurité.

> Le propriétaire d'un actif n'est pas nécessairement son administrateur technique ni son propriétaire juridique.

### 5.5 Comités de sécurité

Un comité de sécurité constitue un mécanisme de coordination et, selon son mandat, de recommandation ou de décision.

**Activités possibles** :
- Examiner les orientations proposées.
- Étudier les arbitrages nécessitant plusieurs directions.
- Suivre les engagements et les décisions antérieures.
- Examiner les écarts significatifs.
- Préparer les décisions relevant de la direction générale.

> **Condition d'efficacité** : le mandat, les participants, la fréquence des réunions et les pouvoirs de décision doivent être explicitement définis.

### 5.6 Autorité, responsabilité, redevabilité et délégation

| Notion | Signification |
|--------|---------------|
| **Autorité** | Pouvoir reconnu de prendre ou d'approuver une décision. |
| **Responsabilité** | Obligation d'accomplir une activité ou de remplir une fonction attribuée. |
| **Redevabilité** | Obligation de rendre compte des décisions et des résultats devant une instance compétente. |
| **Délégation** | Attribution d'un pouvoir ou d'une tâche dans des limites et conditions définies. |

### 5.7 Séparation des fonctions (Segregation of Duties — SoD)

La séparation des fonctions vise à limiter les conflits d'intérêts et les risques associés à une concentration excessive des pouvoirs.

**Exemples d'application** :
- Distinguer l'approbation d'un changement de son exécution.
- Éviter qu'un administrateur valide seul ses propres privilèges.
- Prévoir un contrôle indépendant des opérations sensibles.
- Organiser une voie d'escalade pour les désaccords majeurs.

> Dans une petite organisation, la séparation complète peut être difficile. Des contrôles compensatoires peuvent alors être nécessaires.

### 5.8 La matrice RACI

La matrice RACI est un outil organisationnel permettant d'associer des activités aux différents acteurs impliqués dans leur réalisation.

| Code | Signification |
|------|---------------|
| **R** (Responsible) | Réalise l'activité. |
| **A** (Accountable) | Répond du résultat et détient l'autorité d'approbation prévue pour l'activité. |
| **C** (Consulted) | Apporte son avis avant la décision ou l'exécution. |
| **I** (Informed) | Reçoit les informations pertinentes. |

**Exemple pédagogique : répartition des responsabilités dans une université**

| Activité | DG | RSSI | DSI | Métier |
|----------|----|------|-----|--------|
| Approuver les orientations | A | R | C | C |
| Élaborer un projet de PSSI | A | R | C | C |
| Déployer une mesure technique | I | C | A/R | C |
| Valider les droits métier | I | C | R | A |
| Examiner les résultats de sécurité | A | R | C | C |

> **Bonne pratique** : pour une activité donnée, désigner un responsable final (A) clairement identifié. Plusieurs acteurs peuvent contribuer (R).

---

## 6. Référentiels et normes de gouvernance

### 6.1 Distinctions entre types de référentiels

| Nature | Caractéristique | Exemple |
|--------|-----------------|---------|
| **Norme d'exigences** | Définit des exigences auxquelles un organisme peut démontrer sa conformité | ISO/IEC 27001 |
| **Norme de recommandations** | Fournit des lignes directrices pour organiser ou améliorer des pratiques | ISO/IEC 27014, ISO/IEC 27002 |
| **Cadre de référence** | Structure des résultats, des pratiques ou des capacités | NIST CSF 2.0 |
| **Cadre de gouvernance et de management** | Propose des objectifs, des composants et des pratiques de gouvernance | COBIT 2019 |

> Tous les référentiels ne sont pas destinés à la certification. Leur statut et leur usage doivent être distingués.

### 6.2 ISO/IEC 27014 — Gouvernance de la sécurité

- Fournit des recommandations pour la gouvernance de la sécurité de l'information.
- S'adresse aux instances dirigeantes et aux acteurs impliqués dans l'orientation et la surveillance.
- Apports : relier la sécurité aux objectifs de l'organisation, soutenir les décisions des instances, définir les attentes en matière de responsabilité, favoriser la surveillance des résultats, articuler gouvernance et management.

### 6.3 ISO/IEC 27001 — Système de management (SMSI)

- Spécifie les exigences relatives à l'établissement, à la mise en oeuvre, à la maintenance et à l'amélioration continue d'un SMSI.
- **Dimensions structurantes** : contexte de l'organisation et parties intéressées, leadership et responsabilités, planification et traitement des risques, ressources et compétences, évaluation des performances et amélioration continue.
- Utilisée notamment pour la **certification** d'un SMSI dans un périmètre défini.

### 6.4 ISO/IEC 27002 — Recommandations relatives aux contrôles

- Fournit des recommandations pour les mesures de sécurité de l'information.
- Aide à sélectionner et à mettre en oeuvre des contrôles adaptés au contexte de l'organisation.

**Quatre catégories de contrôles** :
1. **Organisationnels** : politiques, responsabilités, relations avec les fournisseurs.
2. **Humains** : sensibilisation, formation, obligations du personnel.
3. **Physiques** : protection des locaux et des équipements.
4. **Technologiques** : contrôle d'accès, journalisation, sécurité des systèmes.

### 6.5 Articulation des référentiels ISO

```
       ┌──────────────────────┐
       │   ISO/IEC 27014      │
       │ Gouvernance de la    │
       │ sécurité             │
       └──────┬───────────▲───┘
    Orientations│         │Informations
              │         │de pilotage
       ┌──────▼───────────┴───┐
       │   ISO/IEC 27001      │
       │ Exigences du SMSI    │
       └──────┬───────────────┘
    Choix et │
    mise en  │
    oeuvre   │
       ┌──────▼───────────────┐
       │   ISO/IEC 27002      │
       │ Recommandations      │
       │ relatives aux        │
       │ contrôles            │
       └──────────────────────┘
```

> Ces référentiels sont complémentaires, sans constituer une hiérarchie normative.

### 6.6 NIST CSF 2.0 — Cadre de cybersécurité

Le NIST (National Institute of Standards and Technology) propose une structure de résultats permettant aux organisations de comprendre, gérer et communiquer leurs efforts de cybersécurité.

**Six fonctions du CSF 2.0** :

| # | Fonction | Rôle |
|---|----------|------|
| 1 | **Govern** | Établir et surveiller la stratégie et les attentes |
| 2 | **Identify** | Comprendre les risques et les actifs |
| 3 | **Protect** | Mettre en place les protections |
| 4 | **Detect** | Détecter les événements |
| 5 | **Respond** | Agir face aux incidents |
| 6 | **Recover** | Restaurer les capacités affectées |

**La fonction GOVERN** porte sur l'établissement, la communication et la surveillance de la stratégie, des attentes et des politiques de gestion des risques de cybersécurité. Ses catégories :
- **GV.OC** : contexte organisationnel
- **GV.RM** : stratégie de gestion des risques
- **GV.RR** : rôles, responsabilités et autorités
- **GV.PO** : politique
- **GV.OV** : surveillance
- **GV.SC** : gestion des risques de la chaîne d'approvisionnement

### 6.7 COBIT 2019 — Gouvernance et management de l'IT

COBIT (Control Objectives for Information and Related Technologies), développé en 2019 par ISACA, propose un cadre de gouvernance et de management de l'information et des technologies de l'entreprise.

**Domaines d'objectifs** :

| Domaine | Désignation | Nature |
|---------|-------------|--------|
| **EDM** | Evaluate, Direct and Monitor | Gouvernance |
| **APO** | Align, Plan and Organize | Management |
| **BAI** | Build, Acquire and Implement | Management |
| **DSS** | Deliver, Service and Support | Management |
| **MEA** | Monitor, Evaluate and Assess | Management |

**Objectifs pertinents pour la sécurité** :
- EDM03 : Ensured Risk Optimization
- APO12 : Managed Risk
- APO13 : Managed Security
- DSS05 : Managed Security Services
- MEA03 : Managed Compliance With External Requirements

### 6.8 Comparaison des principaux référentiels

| Référentiel | Finalité dominante | Usage principal |
|-------------|-------------------|----------------|
| ISO/IEC 27014 | Gouvernance | Orienter et surveiller la sécurité de l'information |
| ISO/IEC 27001 | Management | Établir et améliorer un SMSI conforme aux exigences |
| ISO/IEC 27002 | Contrôles | Guider le choix et la mise en oeuvre des mesures |
| NIST CSF 2.0 | Gestion de la cybersécurité | Structurer et communiquer les résultats attendus |
| COBIT 2019 | Gouvernance et management I&T | Relier objectifs d'entreprise, technologies et responsabilités |

> Ces référentiels ne sont pas strictement substituables : ils répondent à des besoins différents et peuvent être combinés.

### 6.9 Comment choisir et combiner les référentiels ?

**Critères de choix** :
- Nature des objectifs de l'organisation.
- Exigences légales, contractuelles et réglementaires.
- Maturité organisationnelle et ressources disponibles.
- Périmètre concerné : gouvernance, SMSI, contrôles ou IT.
- Besoin éventuel de démonstration de conformité.

**Exemple d'articulation pour une université** :
- ISO/IEC 27014 pour structurer la gouvernance.
- ISO/IEC 27001 pour organiser le SMSI.
- ISO/IEC 27002 pour guider les contrôles.
- NIST CSF 2.0 pour présenter les résultats de cybersécurité.
- COBIT 2019 pour structurer la gouvernance globale de l'IT.

---

## 7. Politique de sécurité des systèmes d'information (PSSI)

### 7.1 Définition

La PSSI est un **document de référence** qui formalise les orientations, les principes et les exigences générales de sécurité applicables au système d'information d'une organisation.

### 7.2 Fonctions principales

- Traduire les orientations de sécurité en engagements formalisés.
- Définir un cadre commun pour les décisions et les pratiques.
- Préciser les obligations générales des acteurs concernés.
- Servir de référence aux règles et procédures de sécurité.
- Faciliter la communication des exigences au sein de l'organisation.

> La PSSI fixe un cadre de référence ; elle ne constitue pas, à elle seule, un dispositif opérationnel de sécurité.

### 7.3 Positionnement de la PSSI

```
  Orientations de gouvernance
  (Priorités et engagements)
           │
           ▼
         PSSI
  (Principes et exigences générales)
           │
           ▼
  Politiques spécifiques et règles
  (Accès, sauvegarde, usage des ressources)
           │
           ▼
  Procédures et instructions
  (Modalités pratiques de mise en oeuvre)
```

### 7.4 Périmètre et champ d'application

La PSSI doit préciser les activités, les personnes, les systèmes et les informations auxquels ses exigences s'appliquent.

**Exemple pour un établissement universitaire** :
- **Personnes** : personnel, enseignants, étudiants, prestataires selon leurs activités.
- **Services** : ENT, messagerie, plateformes pédagogiques, applications administratives.
- **Informations** : données académiques, administratives et institutionnelles.
- **Environnements** : équipements, réseaux, services hébergés et accès distants.

> Les exclusions éventuelles doivent être explicites et justifiées pour éviter les zones de responsabilité ambiguës.

### 7.5 Structure indicative d'une PSSI

| Rubrique | Contenu attendu |
|----------|-----------------|
| Objet et finalité | Raison d'être de la politique et résultats recherchés |
| Périmètre | Activités, systèmes, informations et acteurs concernés |
| Principes généraux | Engagements et règles directrices de sécurité |
| Responsabilités | Obligations générales et autorités de référence |
| Exigences de sécurité | Orientations relatives aux domaines prioritaires |
| Exceptions | Conditions de demande, d'approbation et de traçabilité |
| Application et contrôle | Modalités de diffusion, de vérification et de traitement des écarts |
| Révision | Responsable du document, version et conditions de mise à jour |

> Structure pédagogique proposée ; il n'existe pas de plan unique imposé à toutes les organisations.

### 7.6 Formulation des exigences de sécurité

Une exigence de PSSI doit exprimer une obligation compréhensible, applicable et suffisamment précise pour permettre une vérification.

**Critères de qualité d'une exigence** :

| # | Critère | Signification |
|---|---------|---------------|
| 1 | **Claire** | Évite les termes ambigus |
| 2 | **Applicable** | Correspond au contexte et aux capacités de l'organisation |
| 3 | **Vérifiable** | Son respect peut être examiné |
| 4 | **Attribuable** | Les acteurs chargés de son application peuvent être identifiés |
| 5 | **Cohérente** | Ne contredit pas les autres règles en vigueur |

**Exemple de formulation** :
- **Insuffisante** : « Les comptes doivent être bien sécurisés. »
- **Améliorée** : « Les comptes disposant de privilèges d'administration doivent utiliser une authentification multifacteur, sauf exception formellement approuvée. »

> La PSSI précise l'obligation ; une procédure décrit les modalités techniques de son application.

### 7.7 Processus d'élaboration d'une PSSI

```
  ┌─────────┐     ┌─────────┐
  │ CADRER  │────►│ RÉDIGER │
  │Périmètre│     │Principes│
  │et       │     │et       │
  │besoins  │     │exigences│
  └─────────┘     └────┬────┘
                       │ Ajustements
  ┌─────────┐     ┌────▼────┐
  │APPROUVER│◄────│CONSULTER│
  │Autorité │     │ Acteurs │
  │compéten.│     │concernés│
  └────┬────┘     └─────────┘
       │
  ┌────▼────────────┐
  │DIFFUSER ET      │
  │APPLIQUER        │
  │Communication et │
  │déclinaison      │
  └─────────────────┘
```

### 7.8 Approbation et autorité

- La PSSI doit être approuvée par une autorité disposant du pouvoir nécessaire pour engager l'organisation dans son périmètre.
- Éléments à formaliser : l'autorité d'approbation, la date d'entrée en vigueur, le périmètre d'application, le responsable du document, les modalités de diffusion, les conditions de révision.

> Une PSSI rédigée par le RSSI n'acquiert pas automatiquement une autorité institutionnelle : son approbation doit être formalisée.

### 7.9 Diffusion et appropriation

La PSSI doit être connue et comprise par les acteurs auxquels elle s'applique.

**Moyens de diffusion** :
- Publication sur un espace institutionnel accessible.
- Communication officielle de son entrée en vigueur.
- Sensibilisation adaptée aux catégories d'utilisateurs.
- Intégration des exigences dans les procédures et contrats pertinents.
- Mise à disposition d'une version à jour.

> La diffusion prouve qu'un document a été communiqué ; elle ne prouve pas nécessairement qu'il est compris ou appliqué.

### 7.10 Gestion des exceptions à la PSSI

Une **exception** est une dérogation explicitement autorisée à une exigence de la PSSI, dans des conditions déterminées.

**Informations à documenter** :
- Exigence concernée.
- Justification de la demande.
- Conséquences et conditions associées.
- Autorité ayant approuvé la dérogation.
- Durée de validité.
- Mesures compensatoires éventuelles.

> Une exception ne doit pas devenir une suppression implicite et permanente de l'exigence.

### 7.11 Vérification de l'application de la PSSI

L'application de la PSSI doit pouvoir être examinée à partir d'éléments observables.

| Exigence | Élément vérifiable |
|----------|--------------------|
| Approbation des accès sensibles | Registre des autorisations |
| Authentification multifacteur | Configuration des comptes concernés |
| Révision des droits | Comptes rendus de revue |
| Gestion des exceptions | Registre des dérogations approuvées |

> La présence d'une preuve documentaire ne suffit pas toujours : sa validité et sa correspondance avec la réalité doivent être examinées.

### 7.12 Révision et maintien de la PSSI

**Déclencheurs possibles d'une révision** :
- Modification importante du système d'information.
- Évolution des activités ou des objectifs institutionnels.
- Nouvelle obligation légale ou contractuelle.
- Écart majeur révélant une exigence insuffisante.
- Révision périodique prévue par l'organisation.

> Chaque révision doit permettre d'identifier la version applicable, les modifications approuvées et leur date d'entrée en vigueur.

---

## 8. Gouvernance des risques et prise de décision

### 8.1 De l'évaluation du risque à la décision

L'évaluation des risques fournit des informations permettant d'éclairer les décisions. La gouvernance détermine les orientations, les limites et les autorités dans lesquelles ces décisions peuvent être prises.

### 8.2 Appétence au risque (risk appetite)

L'appétence au risque représente la nature et l'ampleur des risques qu'une organisation est disposée à prendre ou à conserver dans la poursuite de ses objectifs.

**Exemple pour une université** :
- Faible appétence pour les risques affectant l'intégrité des notes.
- Appétence plus élevée pour des interruptions limitées de services non critiques.
- Approche prudente pour les nouveaux services traitant des données sensibles.

> L'appétence exprime une orientation organisationnelle. Elle doit être traduite en critères de décision utilisables.

### 8.3 Appétence, tolérance et limites

| Notion | Signification |
|--------|---------------|
| **Appétence au risque** | Orientation générale sur les risques que l'organisation est disposée à prendre pour atteindre ses objectifs. |
| **Tolérance au risque** | Variation ou exposition que l'organisation accepte dans un contexte déterminé, selon le cadre de référence retenu. |
| **Limite ou seuil** | Valeur ou condition déclenchant une action, un contrôle ou une escalade. |
| **Critère d'acceptation** | Condition utilisée pour décider si un risque peut être conservé par une autorité habilitée. |

> Les termes « tolérance », « limite » et « seuil » peuvent recevoir des définitions différentes selon les référentiels. Ils doivent être explicitement définis dans le cadre de l'organisation.

### 8.4 Qui peut accepter un risque ?

L'acceptation d'un risque doit relever d'une **autorité explicitement habilitée**, dans les limites de sa délégation.

| Acteur | Rôle dans l'acceptation |
|--------|------------------------|
| Responsable métier | Porte les conséquences sur les activités de son périmètre |
| RSSI | Apporte une expertise, formule un avis et signale les écarts |
| Direction | Arbitre les risques majeurs relevant de son niveau d'autorité |
| DSI | Évalue la faisabilité et met en oeuvre les décisions techniques |

> Le RSSI ne doit pas être considéré automatiquement comme l'autorité d'acceptation de tous les risques.

### 8.5 Circuit de décision relatif aux risques

```
  Résultat de l'évaluation du risque
           │
           ▼
  Examen des critères et des options
           │
           ▼
  Décision par l'autorité habilitée
           │
           ▼
  Documentation et mise en oeuvre
           │
           ▼
  Suivi et réexamen
```

### 8.6 Arbitrage entre sécurité, coûts et objectifs métier

Une décision de sécurité peut avoir des conséquences sur les coûts, les délais, les performances et les usages. L'arbitrage doit considérer l'ensemble de ces dimensions.

| Dimension | Question de décision |
|-----------|---------------------|
| Sécurité | Quelle exposition résiduelle subsiste après la mesure ? |
| Coût | Quel investissement et quelle charge d'exploitation ? |
| Usage | Quel effet sur les utilisateurs ? |
| Conformité | Quelles obligations doivent être respectées ? |

> Un coût faible ne justifie pas une décision qui contrevient à une obligation impérative.

### 8.7 Décider face au risque résiduel

Le risque résiduel est le risque qui subsiste après la mise en oeuvre des mesures de traitement.

**Décisions possibles** :
1. **Accepter** : conserver le risque dans les limites autorisées.
2. **Demander un traitement complémentaire** : réduire davantage l'exposition.
3. **Escalader** : soumettre la décision à une autorité supérieure.
4. **Réexaminer l'activité** : modifier ou abandonner l'activité lorsque cela est nécessaire.

> L'acceptation ne signifie pas la disparition du risque ni l'absence de surveillance.

### 8.8 Documenter une décision d'acceptation

Une décision formelle peut préciser :
- Le risque et l'activité concernés.
- Le niveau d'exposition et les conséquences possibles.
- Les options examinées.
- Les motifs de la décision.
- L'autorité ayant approuvé.
- Les conditions et limites de validité de l'acceptation.
- Les modalités de suivi et de réexamen.

### 8.9 Mécanismes d'escalade des risques

L'escalade consiste à soumettre une décision à un niveau d'autorité supérieur lorsque les limites de délégation sont dépassées.

**Déclencheurs possibles** :
- Dépassement d'un seuil de risque approuvé.
- Conséquences potentielles sur plusieurs directions.
- Désaccord persistant entre responsables.
- Dépassement du budget ou des pouvoirs délégués.
- Exposition à des obligations légales ou contractuelles significatives.

> L'escalade doit conduire à une décision identifiable, et non simplement à une transmission d'information.

---

## 9. Pilotage, conformité et amélioration continue

### 9.1 Pourquoi piloter la sécurité des SI ?

Le pilotage de la sécurité consiste à suivre les résultats du dispositif, à examiner les écarts et à fournir aux responsables les informations nécessaires à leurs décisions.

> Disposer de mesures de sécurité ne signifie pas nécessairement que celles-ci sont efficaces.

### 9.2 Trois dimensions du pilotage

| Dimension | Question | Exemple |
|-----------|----------|---------|
| **Mise en oeuvre** | Les mesures prévues sont-elles déployées ? | Proportion de comptes administrateurs protégés par MFA |
| **Conformité** | Les exigences applicables sont-elles respectées ? | Respect des règles de revue des accès |
| **Efficacité** | Les mesures atteignent-elles les résultats attendus ? | Capacité à détecter et bloquer des accès non autorisés |

> Ces dimensions sont complémentaires. Un contrôle peut être déployé et conforme à une procédure, sans pour autant être suffisamment efficace face aux menaces.

### 9.3 Indicateurs de pilotage de la sécurité

Un **indicateur** est une mesure ou une information structurée permettant de suivre un aspect du dispositif de sécurité et d'éclairer une décision.

**Types d'indicateurs** :

| Type | Finalité | Exemple |
|------|----------|---------|
| **KPI** (Key Performance Indicator) | Suivre la performance d'une activité ou d'un processus | Pourcentage d'actions correctives réalisées dans les délais |
| **KRI** (Key Risk Indicator) | Signaler une évolution de l'exposition au risque | Proportion de comptes privilégiés sans MFA |
| **KCI** (Key Control Indicator) | Suivre l'état ou le fonctionnement d'un contrôle | Pourcentage de comptes privilégiés effectivement couverts par le MFA |

> Un même indicateur peut être interprété différemment selon l'objectif et le cadre de pilotage retenus.

### 9.4 Construire un indicateur pertinent

**Informations à définir** :
1. L'objectif suivi.
2. La définition de l'indicateur.
3. La méthode de calcul.
4. La source des données.
5. La fréquence de mesure.
6. Le responsable du suivi.
7. La cible ou le seuil de décision.

**Exemple — Couverture MFA** :

$$T_{MFA} = \frac{N_{\text{comptes couverts}}}{N_{\text{comptes concernés}}} \times 100$$

> Le numérateur et le dénominateur doivent être définis sur le même périmètre et à la même date.

### 9.5 Interpréter correctement les indicateurs

**Exemple** : une université annonce « 98 % de comptes administrateurs protégés par MFA ».

**Questions nécessaires** :
- Le recensement des comptes est-il exhaustif ?
- Les comptes de secours sont-ils inclus ?
- Le MFA est-il réellement actif et correctement configuré ?
- Les comptes non couverts présentent-ils une exposition particulière ?
- Les données sont-elles récentes ?

> Une valeur élevée ne garantit pas automatiquement un niveau de sécurité satisfaisant.

### 9.6 Tableau de bord de sécurité

Un **tableau de bord** regroupe des indicateurs sélectionnés afin de présenter une vision synthétique de la situation et des points nécessitant une décision.

**Exemple pédagogique (UniNova)** :

| Indicateur | Mesure | Cible | Écart |
|------------|--------|-------|-------|
| Couverture MFA | 92 % | 100 % | -8 pts |
| Revues des accès à échéance | 75 % | 95 % | -20 pts |
| Actions correctives dans les délais | 80 % | 90 % | -10 pts |

### 9.7 Adapter le reporting aux décideurs

| Destinataire | Informations privilégiées |
|--------------|--------------------------|
| Équipes techniques | Écarts de configuration, actions à exécuter, anomalies opérationnelles |
| RSSI et DSI | Tendances, contrôles, non-conformités et plans d'action |
| Direction | Risques significatifs, résultats, arbitrages nécessaires et décisions en attente |

> Le reporting doit faciliter la décision, et non simplement accumuler des données.

### 9.8 Conformité et vérification des exigences

La **conformité** consiste à satisfaire aux exigences applicables à l'organisation, qu'elles soient légales, réglementaires, contractuelles ou internes.

> La conformité aux exigences ne démontre pas, à elle seule, l'absence de vulnérabilités ou de risques résiduels.

### 9.9 Audit de sécurité et de conformité

L'**audit** est un processus systématique, indépendant et documenté permettant d'obtenir des preuves objectives et de les évaluer au regard de critères définis.

**Éléments essentiels** :
- **Critères** : exigences utilisées comme référence.
- **Périmètre** : activités et systèmes examinés.
- **Preuves** : documents, observations et enregistrements.
- **Constats** : conformités, non-conformités et autres observations.
- **Rapport** : résultats et conclusions de l'audit.

> Référence méthodologique : ISO 19011:2018, lignes directrices pour l'audit des systèmes de management.

### 9.10 Traiter les non-conformités

Une **non-conformité** correspond à la non-satisfaction d'une exigence applicable.

**Actions possibles** :
1. Corriger la situation constatée.
2. Rechercher la cause de la non-conformité.
3. Définir une action corrective adaptée.
4. Vérifier son efficacité.

> Corriger un écart ponctuel n'élimine pas nécessairement la cause de sa répétition.

### 9.11 Revue de direction du SMSI

Dans un SMSI conforme à ISO/IEC 27001, la direction examine périodiquement le système de management afin d'en apprécier la pertinence, l'adéquation et l'efficacité.

**Informations examinées** :
- Résultats des mesures et des évaluations.
- Résultats des audits.
- État des non-conformités et des actions correctives.
- Évolution des risques et des opportunités.
- Retours des parties intéressées et changements pertinents.

**Résultat attendu** : la revue doit produire des décisions concernant les améliorations nécessaires et les éventuels changements du SMSI.

### 9.12 Amélioration continue et cycle PDCA

Le cycle **PDCA** (Plan-Do-Check-Act), également appelé roue de Deming, est un modèle d'amélioration continue applicable au management de la sécurité.

| Phase | Action | Application à la sécurité |
|-------|--------|--------------------------|
| **Plan** (Planifier) | Définir les objectifs, les processus et les ressources nécessaires | Établir la politique, identifier les risques, définir le plan de traitement |
| **Do** (Réaliser) | Mettre en oeuvre les plans et les processus définis | Déployer les mesures, former les acteurs, appliquer les procédures |
| **Check** (Vérifier) | Surveiller, mesurer et évaluer les résultats obtenus | Mesurer les indicateurs, réaliser des audits, examiner les écarts |
| **Act** (Agir) | Prendre des décisions pour améliorer le dispositif | Corriger les non-conformités, mettre à jour la politique, ajuster les mesures |

```
       ┌──────────┐
       │   PLAN   │
       │ Planifier│
       └────┬─────┘
            │
       ┌────▼─────┐
       │   DO     │
       │ Réaliser │
       └────┬─────┘
            │
       ┌────▼─────┐
       │  CHECK   │
       │ Vérifier │
       └────┬─────┘
            │
       ┌────▼─────┐
       │   ACT    │
       │  Agir    │
       └────┬─────┘
            │
            └──────► Retour à PLAN
```

> Le PDCA n'est pas un cycle unique : chaque itération doit conduire à une amélioration mesurable du dispositif de sécurité.

---

## 10. Points essentiels à retenir

1. La gouvernance assure l'orientation et la surveillance de la sécurité de l'information ; elle se distingue du management, chargé d'organiser la mise en oeuvre.
2. Elle repose sur des mécanismes de décision, de responsabilité et de reddition de comptes.
3. L'organisation de la sécurité doit préciser les autorités et les responsabilités de chaque acteur (direction, RSSI, DSI, métiers).
4. La matrice RACI clarifie les responsabilités, sans remplacer les délégations formelles.
5. Les référentiels (ISO 27001/27002/27014, NIST CSF, COBIT) répondent à des besoins différents et peuvent être combinés.
6. La PSSI formalise les orientations et les exigences générales ; ses exigences doivent être claires, applicables et vérifiables.
7. L'acceptation d'un risque doit relever d'une autorité habilitée, être documentée et réexaminée.
8. Le pilotage repose sur des indicateurs (KPI, KRI, KCI) pertinents et correctement interprétés.
9. L'audit, la conformité et la revue de direction alimentent l'amélioration continue.
10. Le cycle PDCA structure l'amélioration permanente du SMSI.
