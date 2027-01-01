# Fiche de cours approfondie — Introduction au management de la sécurité informatique

## 1. Définitions fondamentales

### 1.1 Sécurité de l'information

La sécurité de l'information vise à **préserver la confidentialité, l'intégrité et la disponibilité de l'information**. Elle concerne les informations :
- numériques ou physiques ;
- stockées, traitées ou transmises ;
- utilisées par les personnes, les processus et les technologies.

Son périmètre est le plus large : il englobe toute forme d'information, quel que soit son support.

### 1.2 Sécurité informatique

La sécurité informatique porte sur la **protection des matériels, logiciels, réseaux et données numériques**. Elle est un sous-ensemble de la sécurité de l'information, centré sur les composantes technologiques.

### 1.3 Sécurité des systèmes d'information (SSI)

La SSI assure la **protection globale du SI** : technologies, personnes et processus. Elle se situe entre la sécurité de l'information (plus large) et la sécurité informatique (plus restreinte). La SSI vise une protection globale et coordonnée.

| Concept | Périmètre |
|---|---|
| Sécurité de l'information | Protection de l'information, quel que soit son support |
| Sécurité informatique | Protection des matériels, logiciels, réseaux et données numériques |
| Sécurité des SI (SSI) | Protection globale du SI : technologies, personnes et processus |

### 1.4 Management de la sécurité de l'information

Le management de la sécurité de l'information consiste à **organiser, diriger, maîtriser et améliorer les activités destinées à protéger l'information**. Il implique :

1. La définition des objectifs de sécurité.
2. L'identification et le traitement des risques.
3. L'attribution des responsabilités.
4. La mise en œuvre de mesures de protection.
5. L'évaluation et l'amélioration des mesures.

**Idée essentielle** : la technique fournit les moyens ; le management définit les objectifs, les priorités et les responsabilités.

### 1.5 Distinction sécurité technique vs management

| Sécurité technique | Management de la sécurité |
|---|---|
| Installer un pare-feu | Définir les règles de filtrage et les responsabilités |
| Chiffrer des données | Déterminer les informations nécessitant un chiffrement |
| Effectuer des sauvegardes | Fixer les exigences de sauvegarde et de restauration |
| Déployer des correctifs | Organiser la gestion des vulnérabilités |

---

## 2. La triade CIA : objectifs fondamentaux de la sécurité

La sécurité de l'information vise principalement à préserver trois propriétés fondamentales : **Confidentialité, Intégrité et Disponibilité** (triade CIA — Confidentiality, Integrity, Availability).

### 2.1 Confidentialité

**Définition** : garantir que l'information n'est accessible ou divulguée qu'aux personnes, entités ou processus autorisés.

**Mesures de protection (mitigations)** :
- Contrôle d'accès et gestion des droits
- Authentification des utilisateurs
- Chiffrement des informations sensibles

**Exemple** : seuls l'étudiant concerné et les agents habilités peuvent consulter un dossier administratif.

**Violation** : un utilisateur non autorisé consulte les données personnelles des étudiants.

### 2.2 Intégrité

**Définition** : préserver l'exactitude et la complétude des informations et empêcher leur modification non autorisée.

**Mesures de protection** :
- Contrôle des droits de modification
- Fonctions de hachage et signatures numériques
- Journalisation et validation des changements

**Exemple** : une note enregistrée dans le système académique ne doit pas être modifiée sans autorisation.

**Violation** : un attaquant modifie une note de 12/20 en 18/20 dans la base de données.

### 2.3 Disponibilité

**Définition** : garantir que l'information et les services associés sont accessibles et utilisables à la demande par les entités autorisées.

**Mesures de protection** :
- Redondance des équipements et services
- Sauvegardes et procédures de restauration
- Supervision et maintenance des systèmes

**Exemple** : la plateforme pédagogique doit rester accessible aux étudiants pendant les périodes d'examen.

**Violation** : une attaque par déni de service empêche les étudiants d'accéder à la plateforme.

### 2.4 Complémentarité des objectifs CIA

Une information peut être confidentielle mais indisponible, ou disponible mais incorrecte. Les trois propriétés doivent être assurées simultanément. Un même incident peut compromettre **plusieurs propriétés CIA** (ex. : un rançongiciel compromet la disponibilité et potentiellement l'intégrité).

---

## 3. Propriétés complémentaires de sécurité

La triade CIA peut être complétée par d'autres propriétés :

| Propriété | Définition | Exemple |
|---|---|---|
| **Authenticité** | Assurance qu'une entité ou une information est bien ce qu'elle prétend être | Vérifier l'émetteur d'un relevé de notes |
| **Traçabilité** | Capacité à reconstituer les actions et événements sur un système | Conserver l'historique des validations |
| **Non-répudiation** | Capacité à fournir des preuves empêchant une partie de nier une action effectuée | Fournir des preuves de la validation d'un document |

---

## 4. Systèmes d'information et actifs

### 4.1 Système d'information (SI)

**Définition** : un SI est un ensemble organisé de ressources permettant de **collecter, traiter, stocker et diffuser des informations** au sein d'une organisation.

**Principales composantes** :
- **Informations** : données, documents, connaissances
- **Technologies** : matériels, logiciels et réseaux
- **Personnes** : utilisateurs, administrateurs et responsables
- **Processus** : procédures, règles et activités métier

### 4.2 Actifs

**Définition** : un actif est tout élément ayant une **valeur pour une organisation** et nécessitant, à ce titre, une protection adaptée.

Un actif ne se limite pas à un équipement informatique : une information, une compétence ou un processus peut constituer un actif important.

### 4.3 Classification des actifs

| Catégorie | Description | Exemples |
|---|---|---|
| **Actifs essentiels** | Informations ou activités métier indispensables à la mission de l'organisation | Dossiers étudiants, gestion des examens |
| **Actifs supports** | Ressources permettant le fonctionnement des actifs essentiels | Serveurs, applications, réseaux, personnels techniques |

**Relation fondamentale** : une défaillance d'un actif support peut compromettre un actif essentiel.

### 4.4 Dépendances entre actifs

Les actifs essentiels dépendent de ressources humaines, techniques et organisationnelles pour fonctionner. Par exemple, les informations étudiantes (actif essentiel) dépendent du serveur (actif support) qui héberge la base de données.

### 4.5 Valeur et criticité des actifs

Tous les actifs n'ont pas la même importance. Leur criticité dépend des conséquences qu'aurait une atteinte à leur sécurité :
- **Confidentialité** : conséquences d'une divulgation
- **Intégrité** : conséquences d'une altération
- **Disponibilité** : conséquences d'une interruption
- **Importance métier** : contribution aux missions de l'organisation

---

## 5. Menaces, vulnérabilités et incidents

### 5.1 Menace

**Définition** : cause potentielle d'un événement susceptible de porter atteinte à la sécurité d'un SI.

### 5.2 Vulnérabilité

**Définition** : faiblesse d'un actif ou d'une mesure de protection pouvant être exploitée par une menace.

### 5.3 Incident de sécurité

**Définition** : événement qui compromet la confidentialité, l'intégrité ou la disponibilité de l'information.

**Lien** : une menace peut exploiter une vulnérabilité et provoquer un incident de sécurité.

### 5.4 Origines des éléments perturbateurs

| Origine | Exemples |
|---|---|
| **Technique** | Panne matérielle, défaillance logicielle, dysfonctionnement réseau |
| **Humaine** | Erreur de manipulation, fraude, intrusion, sabotage |
| **Naturelle** | Inondation, séisme, foudre, incendie d'origine naturelle |

Représentation ensembliste : EP = EP_T ∪ EP_H ∪ EP_N (les origines peuvent se combiner).

### 5.5 Principales cybermenaces

| Menace | Description |
|---|---|
| **Logiciel malveillant** | Programme conçu pour compromettre un système ou ses données |
| **Hameçonnage (phishing)** | Message trompeur visant à obtenir des informations ou provoquer une action |
| **Rançongiciel (ransomware)** | Logiciel malveillant chiffrant les données et exigeant une rançon |
| **Déni de service (DoS/DDoS)** | Action visant à rendre un service indisponible |
| **Menace interne** | Action malveillante ou erreur d'une personne disposant d'un accès légitime |

---

## 6. Classification des attaques

| Type d'attaque | Principe | Propriété CIA principalement affectée |
|---|---|---|
| **Interception** | Accéder sans autorisation à une information | Confidentialité |
| **Interruption** | Empêcher l'accès à une ressource ou un service | Disponibilité |
| **Modification** | Altérer une information sans autorisation | Intégrité |
| **Fabrication** | Introduire de fausses informations ou de faux messages | Intégrité / Authenticité |

**Remarque** : ces correspondances indiquent les propriétés **principalement** affectées. Une même attaque peut compromettre plusieurs propriétés simultanément.

---

## 7. Évolution des cybermenaces

Les cybermenaces évoluent avec la transformation numérique des organisations :

- **Interconnexion accrue** : multiplication des systèmes et services exposés
- **Professionnalisation** : spécialisation et organisation des groupes cybercriminels
- **Chaînes d'attaque complexes** : combinaison de plusieurs techniques, exploitation des interdépendances
- **Nouveaux environnements** : cloud, mobilité, objets connectés, services externalisés
- **Automatisation** : utilisation d'outils automatisés, notamment fondés sur l'IA

**Enjeu pour le management** : les mesures de sécurité doivent évoluer avec les technologies et les menaces.

---

## 8. Conséquences des incidents de sécurité

| Type de conséquence | Description |
|---|---|
| **Opérationnelle** | Interruption ou dégradation des activités |
| **Financière** | Pertes économiques et coûts de restauration |
| **Juridique** | Non-respect d'obligations légales ou contractuelles |
| **Réputationnelle** | Perte de confiance des usagers et des partenaires |
| **Informationnelle** | Divulgation, altération ou perte de données |

---

## 9. Acteurs et responsabilités en matière de sécurité

### 9.1 Principe général

La sécurité des systèmes d'information est une **responsabilité partagée** : chaque acteur exerce des responsabilités adaptées à son rôle. On distingue une responsabilité principale (Direction, RSSI) et une responsabilité opérationnelle (DSI, équipes techniques).

### 9.2 Responsabilités par acteur

| Acteur | Responsabilités |
|---|---|
| **Direction générale** | Fixer les orientations de sécurité ; allouer les ressources nécessaires ; arbitrer les priorités et les risques |
| **RSSI** | Conseiller la direction ; coordonner les activités de sécurité ; suivre les risques et les incidents ; proposer des améliorations |
| **DSI** | Organiser l'exploitation du SI ; déployer les moyens techniques ; assurer la maintenance |
| **Administrateurs** | Gérer les configurations, les accès, les mises à jour et la supervision des systèmes |
| **Utilisateurs** | Respecter les consignes de sécurité ; protéger leurs accès ; signaler les anomalies |
| **Prestataires** | Respecter les obligations contractuelles et les exigences de sécurité applicables |

### 9.3 Organisation des responsabilités

La Direction valide les priorités et alloue les moyens. Le RSSI coordonne la démarche et rend compte des résultats. La DSI et les équipes techniques contribuent à la mise en œuvre. Le schéma d'organisation est de référence, non universel — il doit être adapté au contexte de chaque organisation.

---

## 10. Synthèse des concepts fondamentaux

| Dimension | Question fondamentale |
|---|---|
| Management de la sécurité | Pourquoi et comment organiser la protection du SI ? |
| Objectifs CIA | Quelles propriétés de l'information doit-on préserver ? |
| Actifs informationnels | Quels éléments ont de la valeur pour l'organisation ? |
| Menaces et vulnérabilités | Quels événements ou faiblesses peuvent compromettre la sécurité ? |
| Acteurs et responsabilités | Qui décide, coordonne et applique les mesures de sécurité ? |

**Idée essentielle** : manager la sécurité consiste à **organiser la protection des actifs** en fonction des objectifs de sécurité, des menaces et des responsabilités.
