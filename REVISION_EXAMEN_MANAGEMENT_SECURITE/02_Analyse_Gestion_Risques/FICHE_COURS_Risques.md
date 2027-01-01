# Fiche de cours approfondie — Identification et évaluation des risques informatiques

## 1. Notion de risque informatique

### 1.1 Définition

Un **risque informatique** correspond à l'effet potentiel de l'incertitude sur les objectifs d'une organisation, en lien avec la sécurité de son système d'information. Un risque décrit un événement incertain et ses conséquences potentielles ; il ne signifie pas qu'un incident s'est déjà produit.

### 1.2 Les cinq composantes d'un risque

| Composante | Signification |
|---|---|
| **Actif** | Élément ayant de la valeur pour l'organisation (base de données, serveur, application, compétence humaine, processus métier). |
| **Menace** | Cause potentielle d'un événement indésirable (attaquant externe, erreur humaine, défaillance matérielle). |
| **Vulnérabilité** | Faiblesse susceptible d'être exploitée par une menace (mot de passe faible, absence de MFA, serveur non mis à jour). |
| **Événement redouté** | Atteinte possible à un objectif de sécurité — confidentialité, intégrité ou disponibilité. |
| **Conséquence** | Effet de l'événement sur les activités ou les objectifs de l'organisation (perte financière, atteinte à la réputation, non-conformité). |

### 1.3 Construction d'un scénario de risque

Un scénario de risque articule les composantes selon la chaîne causale suivante :

```
Menace ──────────────┐
                     ├──► Scénario d'attaque ──► Événement redouté ──► Conséquences
Vulnérabilité ───────┘
         │
    Actif concerné
```

**Exemple universitaire** : Un attaquant externe (menace) exploite un mot de passe administrateur faible (vulnérabilité) pour compromettre un compte (scénario d'attaque), entraînant la divulgation de données étudiantes (événement redouté), avec des conséquences sur la vie privée et la réputation de l'université.

---

## 2. Évaluation d'un risque : vraisemblance et impact

### 2.1 Vraisemblance et probabilité

Il existe deux approches pour estimer l'occurrence d'un risque :

| Critère | Vraisemblance (V) — semi-quantitatif | Probabilité (P) — quantitatif |
|---|---|---|
| **Nature** | Appréciation qualitative par niveaux ou scores | Estimation numérique sur un horizon temporel défini |
| **Expression** | Faible, modérée, élevée, très élevée (scores 1 à 4) | Valeur entre 0 et 1 |
| **Base** | Jugement d'experts, audits, vulnérabilités connues | Données historiques, statistiques, modèles probabilistes |
| **Formule** | R = V × I | R = P × I |
| **Quand l'utiliser** | Lorsqu'on ne dispose pas de données permettant une estimation probabiliste fiable | Lorsqu'une estimation probabiliste justifiée est possible sur un horizon défini |

**Exemple semi-quantitatif** : Compromission d'un compte administrateur — V = 3, I = 4, R = 12.

**Exemple quantitatif** : Probabilité annuelle de panne d'un serveur = 0,20 ; impact = 10 heures d'indisponibilité ; R = 2 heures d'indisponibilité espérée par an.

**Attention** : Un score de vraisemblance de 3 sur 4 ne correspond pas nécessairement à une probabilité de 75 %. Le choix entre les deux approches dépend de la disponibilité et de la fiabilité des données.

### 2.2 Impact

L'impact mesure l'importance des conséquences sur l'organisation si le scénario se réalise. Il peut être financier, opérationnel, juridique, humain ou réputationnel.

---

## 3. Risque inhérent et risque résiduel

| Concept | Définition |
|---|---|
| **Risque inhérent** | Niveau de risque évalué **avant** la prise en compte des mesures de mitigation existantes. |
| **Risque résiduel** | Niveau de risque qui **subsiste après** la mise en œuvre effective des mesures de sécurité. |

**Relation** : Risque inhérent → mesures de mitigation → Risque résiduel

**Point essentiel** : Le risque résiduel n'est pas nécessairement nul. Il doit être comparé aux critères d'acceptabilité définis par l'organisation et faire l'objet d'une décision formelle d'acceptation par une autorité habilitée.

---

## 4. Processus d'analyse et d'évaluation des risques

### 4.1 Démarche générale en cinq étapes

La gestion des risques est une démarche structurée permettant d'identifier les risques, d'apprécier leur importance et de décider des actions appropriées.

```
Définition du contexte     ──►  Identification des risques
et des critères                         │
                                        ▼
                              Analyse des risques
                                        │
                                        ▼
                              Évaluation des risques
                                        │
                                        ▼
                              Traitement des risques
                                        │
                                        ▼
                              Suivi et réexamen
```

La communication et la consultation accompagnent l'ensemble du processus. Le suivi permet de réviser les évaluations lorsque le contexte évolue.

### 4.2 Les trois activités de l'appréciation des risques

| Activité | Objectif | Résultat attendu |
|---|---|---|
| **Identification** | Déterminer les événements susceptibles de compromettre les objectifs de sécurité | Liste de risques documentés avec scénarios et actifs concernés |
| **Analyse** | Estimer le niveau de chaque risque à partir de sa vraisemblance et de ses conséquences | Niveau de risque estimé selon une méthode et des critères définis |
| **Évaluation** | Comparer les niveaux estimés aux critères d'acceptabilité pour déterminer les priorités | Risques classés : acceptable, à traiter, ou nécessitant une analyse complémentaire |

### 4.3 Distinction fondamentale : analyser, évaluer, traiter

- **Analyser** = estimer le niveau de risque (vraisemblance × impact).
- **Évaluer** = comparer ce niveau aux critères d'acceptabilité définis par l'organisation.
- **Traiter** = choisir et mettre en œuvre une réponse adaptée au risque.

---

## 5. Stratégies de traitement des risques

| Stratégie | Principe | Exemple |
|---|---|---|
| **Réduire** (mitiger) | Mettre en œuvre des mesures diminuant la vraisemblance ou les conséquences | Antivirus, IDS/IPS, MFA, formation des utilisateurs |
| **Accepter** | Conserver le risque, sur décision autorisée, lorsque le risque résiduel est jugé acceptable | Accepter un risque résiduel faible après déploiement de mesures |
| **Transférer / partager** | Faire supporter une partie des conséquences par un tiers | Souscrire une cyberassurance, externaliser un service avec clause de responsabilité |
| **Éviter** | Supprimer l'activité ou la situation à l'origine du risque | Abandonner un service exposé lorsque son risque est inacceptable |

**Point clé** : L'acceptation d'un risque doit être une décision autorisée et documentée, fondée sur des critères définis. Elle ne signifie pas l'absence de surveillance.

---

## 6. Échelles et matrice de criticité

### 6.1 Échelle de vraisemblance

| Score | Niveau | Interprétation |
|---|---|---|
| 1 | Faible | Scénario peu plausible |
| 2 | Modérée | Scénario plausible sous certaines conditions |
| 3 | Élevée | Scénario plausible avec conditions favorables |
| 4 | Très élevée | Scénario fortement plausible |

### 6.2 Échelle d'impact

| Score | Niveau | Interprétation |
|---|---|---|
| 1 | Mineur | Perturbation limitée |
| 2 | Modéré | Perturbation significative mais maîtrisable |
| 3 | Majeur | Atteinte importante aux activités |
| 4 | Critique | Atteinte grave aux missions essentielles |

### 6.3 Calcul et matrice de criticité

**Formule** : **R = V × I** (scores de 1 à 16)

| V \ I | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| **4** | 4 | 8 | 12 | **16** |
| **3** | 3 | 6 | 9 | 12 |
| **2** | 2 | 4 | 6 | 8 |
| **1** | 1 | 2 | 3 | 4 |

### 6.4 Seuils de criticité

| Plage | Niveau | Décision |
|---|---|---|
| 1 à 3 | Faible | Acceptable |
| 4 à 6 | Modéré | À surveiller |
| 8 à 9 | Élevé | Traitement prioritaire |
| 12 à 16 | Critique | Traitement urgent |

**Exemple d'application (Université Alpha)** :

| Risque | Scénario | V | I | R | Niveau |
|---|---|---|---|---|---|
| R1 | Compromission du compte administrateur | 3 | 3 | 9 | Élevé |
| R2 | Rançongiciel sur la plateforme | 2 | 4 | 8 | Élevé |
| R3 | Divulgation par droits d'accès excessifs | 4 | 2 | 8 | Élevé |

Hiérarchisation : R1 (9) > R2 et R3 (8, ex aequo). Cependant, R2 présente un impact critique (4) pouvant influencer la décision de traitement malgré un score inférieur à R1.

---

## 7. Norme ISO/IEC 27005:2022

### 7.1 Présentation et positionnement

La norme **ISO/IEC 27005:2022** fournit des recommandations pour gérer les risques liés à la sécurité de l'information au sein d'une organisation. Elle n'impose pas de formule unique ni de matrice universelle.

**Positionnement dans la famille ISO 27000** :

| Référentiel | Rôle principal |
|---|---|
| **ISO/IEC 27001:2022** | Exigences relatives au SMSI (certification possible) |
| **ISO/IEC 27002:2022** | Recommandations sur les mesures de mitigation |
| **ISO/IEC 27005:2022** | Guide pour la gestion des risques liés à la sécurité de l'information |
| **ISO 31000:2018** | Principes et lignes directrices de management des risques (tous domaines) |

**Articulation** : ISO 27001 fixe les exigences du SMSI ; ISO 27005 accompagne la gestion des risques ; ISO 27002 guide le choix et la mise en œuvre des mesures de mitigation.

### 7.2 Caractéristiques principales

- Approche structurée et documentée
- Prise en compte du contexte et des critères de risque propres à l'organisation
- Utilisation possible d'approches qualitatives ou quantitatives
- Réévaluation des risques en fonction des changements
- La norme laisse à l'organisation le choix de ses méthodes d'analyse

### 7.3 Processus de gestion des risques selon ISO 27005

1. **Définition du contexte et des critères** : périmètre, critères d'impact, de vraisemblance, d'acceptation
2. **Appréciation des risques** :
   - Identification (actifs, menaces, vulnérabilités, scénarios)
   - Analyse (estimation du niveau de risque)
   - Évaluation (comparaison aux critères pour déterminer les priorités)
3. **Traitement des risques** : choix des options, plan de traitement (risques, mesures, responsables, ressources, échéances, vérification)
4. **Surveillance et réexamen** : actualisation lors de changements (nouvelle vulnérabilité, modification d'architecture, incident, défaillance d'une mesure)

**Traçabilité** : Les risques identifiés, les évaluations, les traitements et les décisions d'acceptation doivent être documentés pour permettre leur suivi et leur réexamen.

---

## 8. Méthode EBIOS Risk Manager (ANSSI)

### 8.1 Présentation

EBIOS Risk Manager est la méthode française de référence pour l'analyse des risques numériques, développée par l'ANSSI. Elle se structure en **cinq ateliers** successifs et complémentaires.

### 8.2 Les cinq ateliers

#### Atelier 1 — Cadrage et socle de sécurité

- Identifier les **valeurs métier** (activités essentielles à protéger)
- Identifier les **biens supports** (systèmes, applications, données qui soutiennent les valeurs métier)
- Définir les **événements redoutés** (atteintes aux valeurs métier en termes de confidentialité, intégrité, disponibilité)
- Établir le **socle de sécurité** : ensemble des mesures de sécurité de base attendues
- Identifier les **écarts** par rapport à ce socle

**Exemple (Université Gamma)** :
- Valeurs métier : continuité des inscriptions, intégrité des résultats
- Biens supports : application hébergée, base de données, système d'authentification, accès distant prestataire
- Événements redoutés : indisponibilité prolongée des inscriptions (gravité majeure), modification non autorisée des notes
- Écarts du socle : MFA non systématique pour le prestataire, privilèges étendus des comptes de maintenance, sauvegardes non testées

#### Atelier 2 — Sources de risque et objectifs visés

- Identifier les **sources de risque** : acteurs susceptibles de provoquer un événement redouté (cybercriminel, acteur interne malveillant, prestataire compromis)
- Définir leurs **objectifs visés** : ce que la source de risque cherche à obtenir
- Construire des **couples source de risque / objectif visé**

**Exemple** :
- Couple 1 : Cybercriminel / Extorquer l'université en interrompant les inscriptions
- Couple 2 : Acteur interne malveillant / Modifier des résultats académiques à son profit

#### Atelier 3 — Scénarios stratégiques

- Construire des scénarios de haut niveau décrivant les chemins d'attaque empruntés par les sources de risque pour atteindre leurs objectifs
- Identifier les **parties prenantes de l'écosystème** pouvant servir de vecteur (prestataires, fournisseurs, partenaires)

**Exemple** : Le cybercriminel exploite l'accès distant du prestataire de maintenance (point d'entrée) pour compromettre l'application et chiffrer la base de données (scénario via l'écosystème).

#### Atelier 4 — Scénarios opérationnels

- Détailler les **étapes techniques** concrètes du scénario stratégique
- Décrire la séquence : reconnaissance, exploitation, latéralisation, action sur l'objectif

**Exemple** :
1. Reconnaissance : identification des accès distants du prestataire
2. Exploitation : compromission d'un compte de maintenance sans MFA
3. Élévation de privilèges : utilisation des privilèges étendus du compte
4. Action : chiffrement de la base de données et demande de rançon

#### Atelier 5 — Traitement du risque

- Proposer des **mesures de traitement** adaptées à chaque scénario
- Évaluer le **risque résiduel** après traitement
- Organiser le **suivi** des risques résiduels

**Exemple de mesures** :
1. Imposer le MFA pour tous les accès distants du prestataire
2. Appliquer le principe du moindre privilège aux comptes de maintenance
3. Mettre en place une surveillance active des connexions du prestataire
4. Tester régulièrement les sauvegardes et les procédures de restauration

### 8.3 Points forts d'EBIOS RM

- Méthode centrée sur les scénarios d'attaque intentionnels
- Prise en compte explicite de l'écosystème (prestataires, fournisseurs)
- Approche par ateliers facilitant la participation des parties prenantes
- Distinction entre scénarios stratégiques (vision de haut niveau) et opérationnels (détails techniques)

---

## 9. Méthode MEHARI (CLUSIF)

### 9.1 Présentation

MEHARI (Méthode Harmonisée d'Analyse de Risques) est une méthode développée par le CLUSIF. Elle combine un **diagnostic des services de sécurité** avec une **analyse des situations de risque**, en distinguant plusieurs niveaux de risque au cours du temps.

### 9.2 Concepts fondamentaux

#### Diagnostic des services de sécurité

MEHARI procède à un diagnostic de l'état des services de sécurité en place, en évaluant leur qualité et leur capacité à réduire les risques. Les questions clés sont :
- Les comptes sensibles sont-ils correctement protégés ?
- Les droits d'accès sont-ils régulièrement contrôlés ?
- Les incidents peuvent-ils être détectés rapidement ?
- La capacité de restauration est-elle démontrée ?

#### Les trois niveaux de risque

| Niveau | Définition |
|---|---|
| **Risque intrinsèque** | Risque évalué en l'absence totale de mesures de sécurité. Il dépend de la gravité des conséquences et de l'exposition naturelle de l'organisation. |
| **Risque actuel** | Risque tenant compte des mesures de sécurité effectivement en place. Il reflète l'état réel de l'exposition de l'organisation. |
| **Risque futur** | Risque estimé après la mise en œuvre de mesures complémentaires envisagées. Il permet de comparer l'efficacité attendue des investissements. |

**Distinction essentielle** : Le passage du risque intrinsèque au risque actuel dépend de la qualité des mesures existantes. Le passage du risque actuel au risque futur dépend de la pertinence et de l'efficacité des mesures complémentaires.

#### Les quatre fonctions des mesures de sécurité

| Fonction | Rôle | Exemple |
|---|---|---|
| **Dissuasion** | Décourager les attaquants potentiels | Politique de sanctions, surveillance visible |
| **Prévention** | Empêcher ou réduire la probabilité d'occurrence | MFA, pare-feu, contrôle d'accès, chiffrement |
| **Confinement** (protection) | Limiter la propagation et les conséquences d'un incident | Segmentation réseau, isolation des systèmes, limitation des privilèges |
| **Palliation** (récupération) | Restaurer les services et les données après un incident | Sauvegardes, plan de reprise, procédures de restauration |

### 9.3 Application à l'étude de cas AlphaCommerce

**Contexte** : Plateforme e-commerce, 80 000 clients, 20 000 $/jour de ventes.

**Enjeux de sécurité classifiés** :
- Divulgation massive des données clients : critique (niveau 4)
- Indisponibilité de la plateforme 24h : critique (niveau 4)
- Modification frauduleuse de commandes : majeur (niveau 3)

**Scénarios analysés** :

| Réf. | Scénario | Conséquences métier |
|---|---|---|
| R1 | Compromission d'un compte administrateur → divulgation données clients | Critiques (confidentialité) |
| R2 | Incident affectant la plateforme, restauration échoue, interruption 24h | Critiques (disponibilité) |
| R3 | Accès non autorisé au système de commandes → modifications frauduleuses | Majeures (intégrité) |

**Constats d'audit affectant le risque actuel** :
- 5 comptes administrateurs sur 12 sans MFA
- Administration à distance autorisée
- Revue des habilitations datant de 18 mois
- Journaux collectés mais non analysés régulièrement
- Sauvegardes quotidiennes sans test de restauration documenté

**Application des fonctions de mesures** :
- Dissuasion : politique formelle d'usage et de sanctions
- Prévention : activation du MFA sur tous les comptes administrateurs, revue trimestrielle des habilitations
- Confinement : segmentation des accès, limitation des privilèges administrateurs
- Palliation : tests réguliers de restauration, procédures de reprise documentées

---

## 10. Comparaison des méthodes d'analyse de risques

| Critère | ISO/IEC 27005 | EBIOS Risk Manager | MEHARI |
|---|---|---|---|
| **Origine** | ISO (internationale) | ANSSI (France) | CLUSIF (France) |
| **Nature** | Norme de recommandations | Méthode d'analyse des risques | Méthode d'analyse des risques |
| **Approche** | Cadre générique et adaptable | Centrée sur les scénarios d'attaque intentionnels | Centrée sur le diagnostic des services de sécurité |
| **Structure** | Processus en 4 phases | 5 ateliers collaboratifs | Diagnostic + analyse de situations de risque |
| **Spécificité** | Ne prescrit pas de méthode particulière | Prise en compte de l'écosystème, scénarios stratégiques et opérationnels | Distinction risque intrinsèque / actuel / futur, 4 fonctions de mesures |
| **Certification** | Non (mais intégrée au SMSI 27001) | Non | Non |
| **Complémentarité** | Cadre dans lequel EBIOS et MEHARI peuvent s'inscrire | Peut être utilisée pour satisfaire les exigences d'ISO 27005 | Peut être utilisée pour satisfaire les exigences d'ISO 27005 |

**Points de convergence** :
- Toutes reposent sur l'identification des actifs, des menaces et des vulnérabilités
- Toutes aboutissent à une hiérarchisation des risques et à des décisions de traitement
- Toutes exigent une documentation et un suivi des risques

**Points de divergence** :
- ISO 27005 est un cadre de référence, pas une méthode opérationnelle détaillée
- EBIOS RM se concentre sur les menaces intentionnelles et les chemins d'attaque via l'écosystème
- MEHARI met l'accent sur l'évaluation des services de sécurité existants et la comparaison temporelle des niveaux de risque

---

## 11. Documentation et traçabilité

Pour chaque risque, la documentation doit conserver :
- Le scénario et les actifs concernés
- Les hypothèses et critères utilisés
- Le niveau estimé et sa justification
- La décision issue de l'évaluation (acceptable, à traiter, à approfondir)
- Le plan de traitement : mesures, responsables, ressources, échéances
- Les conditions d'acceptation du risque résiduel et l'autorité ayant approuvé
- Les modalités de suivi et les déclencheurs de réexamen

**Déclencheurs de réexamen** : découverte d'une vulnérabilité critique, modification de l'architecture informatique, apparition d'une nouvelle menace, incident de sécurité, défaillance d'une mesure de protection.
