# Tableaux Comparatifs — Management de la Sécurité Informatique

> Synthèse des principales comparaisons à maîtriser pour l'examen. Chaque tableau est accompagné de notes explicatives.

---

## 1. ISO/IEC 27001 vs ISO/IEC 27002 vs ISO/IEC 27005

| Critère | ISO/IEC 27001 | ISO/IEC 27002 | ISO/IEC 27005 |
|---|---|---|---|
| **Nature** | Norme d'exigences | Norme de recommandations | Norme de recommandations |
| **Objet principal** | Établir, mettre en oeuvre, maintenir et améliorer un SMSI | Fournir des recommandations pour les mesures (contrôles) de sécurité | Guider la gestion des risques liés à la sécurité de l'information |
| **Type** | Exigences (« shall ») | Recommandations (« should ») | Recommandations (« should ») |
| **Certification possible** | Oui (audit par organisme accrédité) | Non (guide d'accompagnement) | Non (guide méthodologique) |
| **Utilisateurs principaux** | Direction, RSSI, auditeurs | Équipes de mise en oeuvre, RSSI | Analystes de risques, RSSI |
| **Relation aux autres** | Cadre central du SMSI | Soutient le choix des contrôles exigés par 27001 | Accompagne la gestion des risques exigée par 27001 |

**Notes :**
- ISO 27001 fixe *ce qui est exigé* ; ISO 27002 guide *comment mettre en oeuvre les contrôles* ; ISO 27005 guide *comment gérer les risques*.
- Utiliser ISO 27001 ne signifie pas être certifié : la certification suppose un audit externe indépendant.
- ISO 27005 n'impose ni formule de calcul unique ni matrice universelle.

---

## 2. ISO/IEC 27005 vs EBIOS Risk Manager vs MEHARI

| Critère | ISO/IEC 27005 | EBIOS Risk Manager | MEHARI |
|---|---|---|---|
| **Origine** | ISO (internationale) | ANSSI (France) | CLUSIF (France) |
| **Type** | Norme de recommandations | Méthode opérationnelle | Méthode opérationnelle |
| **Approche** | Cadre générique et adaptable | Scénarios d'attaque intentionnels (du stratégique à l'opérationnel) | Diagnostic des services de sécurité existants |
| **Processus / Étapes** | Contexte → Appréciation (identification, analyse, évaluation) → Traitement → Surveillance | 5 ateliers : 1) Cadrage et socle ; 2) Sources de risque ; 3) Scénarios stratégiques ; 4) Scénarios opérationnels ; 5) Traitement | Classification des enjeux → Diagnostic des services → Analyse des situations de risque → Traitement |
| **Notion clé** | Risque = vraisemblance × impact | Couples source de risque / objectif visé, scénarios d'attaque | Risque intrinsèque, risque actuel, risque futur ; fonctions des mesures (dissuasion, prévention, confinement, palliation) |
| **Forces** | Flexibilité, compatibilité SMSI, reconnaissance internationale | Analyse fine des menaces intentionnelles, prise en compte de l'écosystème | Évaluation de la qualité des mesures existantes, vision dynamique du risque |
| **Limites** | Ne fournit pas d'outils opérationnels prêts à l'emploi | Plus complexe, orientée menaces intentionnelles | Nécessite un diagnostic approfondi des services de sécurité |
| **Quand l'utiliser** | Cadrage général de la gestion des risques dans un SMSI | Analyse approfondie de risques intentionnels ciblés | Évaluation de l'efficacité des mesures de sécurité en place et suivi dans le temps |

**Notes :**
- Ces méthodes ne sont pas substituables mais complémentaires.
- ISO 27005 fournit le cadre ; EBIOS RM et MEHARI fournissent des démarches opérationnelles.
- Dans le TP intégrateur, les trois démarches sont mobilisées conjointement.

---

## 3. PCA vs PRA

| Critère | PCA | PRA (informatique) |
|---|---|---|
| **Finalité** | Maintenir les activités prioritaires à un niveau acceptable | Rétablir les services informatiques interrompus |
| **Orientation** | Métier et organisationnelle | Principalement technique |
| **Périmètre** | Processus, personnel, locaux, fournisseurs et SI | Applications, données, réseaux et infrastructures |
| **Approche** | Fonctionnement alternatif ou dégradé | Restauration, reconstruction ou basculement |
| **Résultat attendu** | Activités essentielles assurées à un niveau acceptable | Services numériques rétablis selon les objectifs fixés (RTO, RPO) |
| **Exemple** | Continuer les inscriptions par une procédure temporaire manuelle | Restaurer la plateforme d'inscription depuis les sauvegardes |

**Notes :**
- Le PRA informatique est un dispositif de soutien au PCA lorsque les activités dépendent des systèmes numériques.
- Le PCA et le PRA doivent être cohérents entre eux et avec la stratégie de traitement des risques.
- Un PCA sans PRA risque de ne pas pouvoir rétablir les activités si elles dépendent du SI.

---

## 4. RTO vs RPO vs MTPD

| Critère | MTPD | RTO | RPO |
|---|---|---|---|
| **Signification** | Maximum Tolerable Period of Disruption | Recovery Time Objective | Recovery Point Objective |
| **Question principale** | Jusqu'à quand l'interruption reste-t-elle tolérable ? | Dans quel délai faut-il reprendre l'activité ? | Jusqu'à quel point antérieur peut-on restaurer les données ? |
| **Ce que ça mesure** | Limite d'acceptabilité métier | Objectif de délai de reprise du service | Objectif de perte temporelle maximale de données |
| **Nature** | Seuil métier (conséquences inacceptables au-delà) | Objectif technique et organisationnel | Objectif technique lié aux données |
| **Exemple** | MTPD = 6 heures | RTO = 2 heures | RPO = 15 minutes |
| **Relation** | — | RTO < MTPD (obligatoirement) | Indépendant du RTO mais complémentaire |

**Notes :**
- **Relation fondamentale** : RTO < MTPD. La marge entre les deux permet de gérer les imprévus.
- Le MTPD est une *limite métier* ; le RTO est un *objectif de reprise* ; le RPO est un *objectif de restauration des données*.
- Un RPO de 15 minutes ne signifie PAS que le service sera rétabli en 15 minutes (c'est le RTO).
- Le RTO est un objectif, pas une garantie : il doit être confronté aux capacités techniques réelles.
- Erreur fréquente : confondre le MTPD avec le RTO, ou définir le RTO uniquement à partir des capacités techniques existantes.

---

## 5. DSI vs RSSI

| Dimension | RSSI | DSI |
|---|---|---|
| **Mission** | Piloter et coordonner la sécurité de l'information | Piloter les services et infrastructures IT |
| **Responsabilités** | Proposer les politiques, conseiller et suivre les risques | Organiser l'exploitation et les projets techniques |
| **Décisions** | Recommander les exigences et signaler les écarts | Choisir les moyens techniques dans le cadre autorisé |
| **Reddition de comptes** | Présenter la situation de sécurité et les alertes | Présenter les performances et les contraintes IT |
| **Point de vigilance** | Le RSSI et la DSI doivent coopérer, mais leurs responsabilités ne doivent pas créer une situation où un même acteur décide, exécute et contrôle seul ses propres actions |

**Notes :**
- Le RSSI n'est pas nécessairement subordonné à la DSI. Son rattachement varie selon l'organisation.
- En cas de désaccord entre DSI et RSSI, un mécanisme d'escalade vers la direction doit être prévu.
- Le RSSI ne doit pas être automatiquement considéré comme l'autorité d'acceptation de tous les risques.

---

## 6. Menace vs Vulnérabilité vs Risque

| Critère | Menace | Vulnérabilité | Risque |
|---|---|---|---|
| **Définition** | Cause potentielle d'un événement susceptible de porter atteinte à la sécurité du SI | Faiblesse d'un actif ou d'une mesure de protection pouvant être exploitée | Effet potentiel de l'incertitude sur les objectifs de l'organisation |
| **Nature** | Externe ou interne à l'organisation | Interne (faiblesse de l'organisation ou de ses actifs) | Combinaison de la menace, de la vulnérabilité et des conséquences |
| **Exemples** | Cybercriminel, rançongiciel, incendie, erreur humaine | Mot de passe faible, absence de MFA, serveurs non mis à jour | Compromission du compte admin entraînant la divulgation de données |
| **Relation** | Une menace *exploite* une vulnérabilité → provoque un événement redouté → entraîne des conséquences. Le risque est l'évaluation globale de ce scénario. |

**Notes :**
- Une menace sans vulnérabilité associée ne constitue pas un risque immédiat.
- Une vulnérabilité sans menace identifiée reste un point à corriger (principe de défense en profondeur).
- Origines des menaces : techniques (EP_T), humaines (EP_H), naturelles (EP_N). Les origines peuvent se combiner.

---

## 7. Stratégies de traitement du risque

| Critère | Réduction | Évitement | Transfert / Partage | Acceptation |
|---|---|---|---|---|
| **Principe** | Mettre en oeuvre des mesures diminuant la vraisemblance ou les conséquences | Supprimer l'activité ou la situation à l'origine du risque | Faire supporter une partie des conséquences par un tiers | Conserver le risque, sur la base d'une décision autorisée |
| **Exemple** | Activer la MFA, déployer un IDS/IPS | Abandonner un service exposé dont le risque est inacceptable | Souscrire une cyberassurance | Accepter un risque résiduel faible sur un service non critique |
| **Quand l'utiliser** | Quand le risque dépasse l'acceptabilité mais que l'activité est nécessaire | Quand aucune mesure ne peut ramener le risque à un niveau acceptable | Quand les conséquences financières ou opérationnelles peuvent être partagées | Quand le risque résiduel est dans les limites définies par l'organisation |
| **Effet sur le risque résiduel** | Réduit (mais ne l'élimine pas) | Éliminé (mais l'activité aussi) | Partagé (risque opérationnel subsiste) | Inchangé (mais formellement documenté) |

**Notes :**
- Le choix d'une stratégie dépend du niveau de risque, des objectifs de sécurité et des contraintes de l'organisation.
- Plusieurs stratégies peuvent être combinées pour un même risque.
- L'acceptation n'est pas l'ignorance : elle suppose évaluation, décision formelle par une autorité habilitée et réexamen périodique.

---

## 8. Gouvernance vs Management

| Dimension | Gouvernance | Management |
|---|---|---|
| **Finalité** | Orienter et surveiller | Planifier et exécuter |
| **Question** | Quels résultats atteindre ? | Comment les atteindre ? |
| **Décisions** | Priorités, orientations, limites et arbitrages | Plans, ressources, processus et mesures |
| **Responsabilité** | Instance dirigeante selon le cadre de l'organisation | Direction exécutive et responsables désignés |
| **Suivi** | Vérification des résultats et de l'alignement stratégique | Suivi des activités, des moyens et des performances |

**Notes :**
- La gouvernance fixe les orientations et surveille les résultats ; le management organise leur mise en oeuvre.
- Ces fonctions sont complémentaires et peuvent impliquer certains acteurs communs.
- Trois fonctions de gouvernance : **évaluer** (besoins, contraintes, options), **orienter** (priorités, décisions, limites), **surveiller** (résultats, écarts, conformité).
- Schéma inspiré de l'ISO/IEC 38500 et de l'ISO/IEC 27014.

---

## 9. KPI vs KRI vs KCI

| Critère | KPI | KRI | KCI |
|---|---|---|---|
| **Sigle** | Key Performance Indicator | Key Risk Indicator | Key Control Indicator |
| **Finalité** | Suivre la performance d'une activité ou d'un processus | Signaler une évolution de l'exposition au risque | Suivre l'état ou le fonctionnement d'un contrôle |
| **Ce que ça mesure** | Efficacité des actions (résultats produits) | Évolution du risque (signaux d'alerte) | État des mesures de sécurité (déploiement, fonctionnement) |
| **Exemple** | % d'actions correctives réalisées dans les délais | Proportion de comptes privilégiés sans MFA | % de comptes privilégiés effectivement couverts par le MFA |

**Notes :**
- Un même indicateur peut être interprété différemment selon l'objectif de pilotage retenu.
- Un indicateur n'est utile que s'il correspond à une question de pilotage et peut conduire à une décision.
- Construction d'un indicateur pertinent : objectif suivi, définition, méthode de calcul, source de données, fréquence, responsable, cible ou seuil de décision.
- Formule exemple : T_MFA = (N_comptes couverts / N_comptes concernés) × 100.
- Attention : une valeur élevée d'un indicateur (ex. 98% de couverture MFA) ne garantit pas un niveau de sécurité satisfaisant si le périmètre est incomplet ou si le MFA n'est pas correctement configuré.

---

## 10. Types de sauvegarde

| Critère | Complète | Incrémentale | Différentielle |
|---|---|---|---|
| **Principe** | Copie de l'ensemble des données sélectionnées | Copie des modifications depuis la dernière sauvegarde pertinente (complète ou incrémentale) | Copie des modifications depuis la dernière sauvegarde complète |
| **Volume de données** | Élevé (toutes les données à chaque fois) | Faible (seules les modifications récentes) | Moyen (croissant entre deux complètes) |
| **Restauration** | Simple (un seul jeu de données) | Plus complexe (nécessite la complète + toutes les incrémentales) | Intermédiaire (complète + dernière différentielle) |
| **Fréquence type** | Hebdomadaire ou mensuelle | Quotidienne | Quotidienne |

**Notes :**
- La **règle 3-2-1** recommande : 3 copies des données, 2 types de supports ou technologies de stockage, 1 copie hors site.
- Les sauvegardes hors ligne ou isolées protègent contre les compromissions du système principal (ex. rançongiciel).
- Une sauvegarde n'est utile que si elle est récupérable, cohérente et régulièrement testée.
- La vérification périodique de la restauration est indispensable (constat récurrent d'audit : sauvegardes réalisées mais jamais testées).

---

## 11. Sites de secours

| Critère | Froid | Tiède | Chaud |
|---|---|---|---|
| **Préparation** | Ressources à installer ou à configurer | Ressources partiellement préparées | Ressources largement opérationnelles |
| **Délai de reprise** | Généralement long (jours) | Intermédiaire (heures) | Potentiellement rapide (minutes à heures) |
| **Coût** | Souvent plus faible | Intermédiaire | Souvent plus élevé |
| **Limite** | Déploiement et restauration nécessaires | Activation et synchronisation nécessaires | Complexité et dépendances accrues |

**Notes :**
- Ces catégories sont indicatives. Le délai réel dépend aussi des équipes, des données et des procédures.
- Aucune de ces architectures ne garantit à elle seule un RTO ou un RPO donné.
- Le choix dépend des exigences métier (MTPD, RTO, RPO), du budget et des contraintes techniques.

---

## 12. Réplication synchrone vs asynchrone

| Critère | Synchrone | Asynchrone |
|---|---|---|
| **Principe** | Confirmation après validation sur toutes les copies requises par le protocole | Propagation des modifications avec un décalage possible |
| **Perte de données** | Peut fortement la réduire pour les écritures confirmées | Les modifications non répliquées peuvent être perdues |
| **Contraintes** | Latence, disponibilité et coût de coordination | Retard de réplication et risque de divergence |
| **Usage** | Services nécessitant une forte cohérence des données | Secours distant et tolérance à un certain décalage |

**Notes :**
- La réplication (synchrone ou asynchrone) ne remplace PAS les sauvegardes indépendantes.
- Une réplication peut propager des suppressions, des corruptions ou des modifications malveillantes vers les copies.
- Les sauvegardes indépendantes (avec historique de versions, copies isolées ou immuables) restent nécessaires comme protection complémentaire.

---

## 13. NIST CSF 2.0 vs ISO/IEC 27001 vs COBIT 2019

| Critère | NIST CSF 2.0 | ISO/IEC 27001 | COBIT 2019 |
|---|---|---|---|
| **Origine** | NIST (États-Unis) | ISO/IEC (internationale) | ISACA (internationale) |
| **Finalité** | Structurer et communiquer les résultats de cybersécurité | Établir et améliorer un SMSI conforme aux exigences | Relier la gouvernance et le management de l'IT aux objectifs de l'entreprise |
| **Structure** | 6 fonctions : Govern, Identify, Protect, Detect, Respond, Recover | Clauses d'exigences + Annexe A (contrôles) | 5 domaines : EDM (gouvernance), APO, BAI, DSS, MEA (management) |
| **Certification** | Non | Oui | Non (mais évaluations de maturité possibles) |
| **Usage principal** | Présentation synthétique des résultats, cadre de communication | Certification du SMSI, conformité démontrable | Gouvernance globale de l'IT, alignement stratégique |
| **Périmètre** | Cybersécurité | Sécurité de l'information | Gouvernance et management de l'information et des technologies |

**Notes :**
- Ces référentiels ne sont pas strictement substituables : ils répondent à des besoins différents et peuvent être combinés.
- Exemple d'articulation pour une université :
  - ISO/IEC 27014 pour structurer la gouvernance de la sécurité.
  - ISO/IEC 27001 pour organiser le SMSI.
  - ISO/IEC 27002 pour guider les contrôles.
  - NIST CSF 2.0 pour présenter les résultats de cybersécurité.
  - COBIT 2019 pour relier la gouvernance de la sécurité au management global de l'IT.
- La fonction **GOVERN** du NIST CSF 2.0 (ajoutée en version 2.0) rend explicite la dimension organisationnelle et décisionnelle de la cybersécurité.
- Les objectifs COBIT pertinents pour la sécurité : EDM03 (Ensured Risk Optimization), APO12 (Managed Risk), APO13 (Managed Security), DSS05 (Managed Security Services), MEA03 (Managed Compliance).

---

## 14. Classification des attaques et propriétés CIA

| Type d'attaque | Principe | Propriété CIA principalement affectée | Exemple |
|---|---|---|---|
| **Interception** | Accéder sans autorisation à une information | Confidentialité | Lecture non autorisée des courriels |
| **Interruption** | Empêcher l'accès à une ressource ou un service | Disponibilité | Plateforme universitaire rendue inaccessible par DDoS |
| **Modification** | Altérer une information sans autorisation | Intégrité | Altération d'une note dans le système académique |
| **Fabrication** | Introduire de fausses informations ou de faux messages | Intégrité / Authenticité | Création d'un faux relevé de notes |

**Notes :**
- Ces correspondances indiquent les propriétés *principalement* affectées. Une même attaque peut en compromettre plusieurs simultanément.
- Exemple combiné : un rançongiciel compromet la disponibilité (chiffrement des fichiers) et potentiellement l'intégrité (altération des données).

---

## 15. Actifs essentiels vs Actifs supports

| Critère | Actifs essentiels | Actifs supports |
|---|---|---|
| **Nature** | Informations ou activités métier indispensables | Ressources techniques, humaines ou organisationnelles |
| **Rôle** | Ce que l'organisation doit protéger en priorité | Ce qui permet le fonctionnement des actifs essentiels |
| **Exemples** | Dossiers étudiants, processus de validation des notes | Serveur, application de gestion, administrateurs, réseau |
| **Relation** | Dépendent des actifs supports pour fonctionner | Leur défaillance peut compromettre les actifs essentiels |

---

## 16. Incident vs Sinistre vs Crise

| Critère | Incident | Sinistre | Crise |
|---|---|---|---|
| **Définition** | Événement qui perturbe ou menace un service | Événement provoquant des dommages ou une interruption importante | Situation grave exigeant une coordination et des décisions exceptionnelles |
| **Exemple** | Indisponibilité temporaire d'un serveur | Incendie d'une salle informatique | Cyberattaque paralysant plusieurs services essentiels |
| **Activation PCA** | Pas nécessairement | Possible selon la gravité | Probable |

**Notes :**
- Un incident ne devient pas nécessairement un sinistre ou une crise.
- L'activation du PCA ou du PRA dépend de critères prédéfinis, notamment la gravité et les conséquences de l'interruption.

---

## 17. Les 5 ateliers d'EBIOS Risk Manager

| Atelier | Intitulé | Objectif | Résultat |
|---|---|---|---|
| **1** | Cadrage et socle de sécurité | Identifier les valeurs métier, les biens supports, les événements redoutés et les écarts du socle de sécurité | Périmètre, valeurs métier, biens supports, événements redoutés, écarts de sécurité |
| **2** | Sources de risque | Construire les couples source de risque / objectif visé | Liste des sources de risque et de leurs objectifs |
| **3** | Scénarios stratégiques | Élaborer des scénarios d'attaque de haut niveau impliquant l'écosystème | Scénarios stratégiques documentés |
| **4** | Scénarios opérationnels | Détailler les étapes techniques d'un scénario d'attaque | Scénarios opérationnels avec modes opératoires |
| **5** | Traitement du risque | Proposer des mesures de traitement et organiser le suivi des risques résiduels | Plan de traitement et suivi des risques résiduels |

---

## 18. Fonctions des mesures de sécurité (MEHARI)

| Fonction | Objectif | Exemple |
|---|---|---|
| **Dissuasion** | Décourager un attaquant potentiel | Politique de sanctions affichée, traçabilité visible |
| **Prévention** | Empêcher la réalisation d'une attaque | Authentification multifacteur, pare-feu, correctifs |
| **Confinement** | Limiter la propagation ou l'impact d'un incident | Segmentation réseau, isolation d'un système compromis |
| **Palliation** | Atténuer les conséquences après un incident | Sauvegardes, plan de reprise, communication de crise |

---

## 19. Processus d'élaboration d'une PSSI

| Étape | Action | Point de vigilance |
|---|---|---|
| **1. Cadrer** | Définir le périmètre et les besoins | Préciser les activités, systèmes, personnes et informations concernés |
| **2. Rédiger** | Formuler les principes et les exigences | Exigences claires, applicables, vérifiables, attribuables, cohérentes |
| **3. Consulter** | Associer les acteurs concernés (DSI, métier, RSSI) | Ne pas limiter la consultation aux seuls informaticiens |
| **4. Approuver** | Soumettre à l'autorité compétente | La PSSI rédigée par le RSSI n'acquiert pas automatiquement une autorité institutionnelle |
| **5. Diffuser et appliquer** | Communiquer et intégrer dans les procédures | La diffusion prouve que le document a été communiqué, pas qu'il est compris ou appliqué |

**Notes :**
- La consultation peut entraîner plusieurs cycles de révision avant l'approbation.
- Un mécanisme formel de gestion des exceptions (dérogations) doit être prévu : justification, autorité d'approbation, durée de validité, mesures compensatoires.

---

## 20. Cycle PDCA et amélioration continue du SMSI

| Phase | Signification | Action dans le SMSI |
|---|---|---|
| **Plan** | Planifier | Définir les objectifs, les politiques, les processus et les ressources nécessaires |
| **Do** | Réaliser | Mettre en oeuvre les mesures planifiées |
| **Check** | Vérifier | Surveiller, mesurer, auditer et évaluer les résultats par rapport aux objectifs |
| **Act** | Agir | Corriger les écarts, traiter les non-conformités et engager les améliorations |

**Notes :**
- Le cycle PDCA est au coeur d'ISO/IEC 27001 et de tout SMSI.
- La revue de direction (Check/Act) examine périodiquement la pertinence, l'adéquation et l'efficacité du SMSI.
- L'amélioration continue ne se limite pas à corriger les écarts : elle inclut l'adaptation aux changements de contexte, de menaces et d'objectifs.

---

> *Tableaux basés sur les supports de cours du Dr. Babacar MBAYE (Université Alioune Diop, 2026-2027). Les contenus sont des synthèses pédagogiques.*
