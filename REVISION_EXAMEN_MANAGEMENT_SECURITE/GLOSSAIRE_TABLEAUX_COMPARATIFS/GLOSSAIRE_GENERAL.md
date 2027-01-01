# Glossaire Général — Management de la Sécurité Informatique

> Ce glossaire regroupe l'ensemble des termes techniques et acronymes rencontrés dans les supports du cours de Management de la Sécurité Informatique (Master 2 UAD, Dr. Babacar MBAYE). Les termes sont classés par ordre alphabétique.

---

## A

### Acceptation du risque

- **Définition précise** : Décision autorisée et documentée de conserver un risque résiduel, prise par une autorité habilitée, dans les limites de sa délégation.
- **Explication simple** : L'organisation décide de vivre avec un risque donné parce que le coût de son traitement dépasse les bénéfices attendus ou parce que le risque est jugé suffisamment faible.
- **Exemple** : La direction générale accepte formellement le risque lié à l'absence de redondance du serveur de rapports internes (activité non prioritaire, MTPD long).
- **Distinction** : Ne pas confondre avec l'*ignorance* du risque. L'acceptation suppose une évaluation préalable, une décision formelle et un réexamen périodique. Un risque non identifié n'est pas un risque accepté.

### Actif

- **Définition précise** : Tout élément ayant de la valeur pour une organisation et nécessitant, à ce titre, une protection adaptée.
- **Explication simple** : Ce que l'organisation doit protéger — pas uniquement du matériel informatique, mais aussi des informations, des compétences ou des processus.
- **Exemple** : La base de données des étudiants, le serveur d'hébergement, les compétences des administrateurs, le processus de validation des notes.
- **Distinction** : Un actif se distingue d'une simple ressource par le fait qu'il est associé à une valeur identifiable pour l'organisation. On distingue les *actifs essentiels* des *actifs supports*.

### Actif essentiel

- **Définition précise** : Information ou activité métier indispensable à la mission de l'organisation, dont la compromission entraînerait des conséquences significatives.
- **Explication simple** : Ce qui est au cœur du métier — les données ou processus dont l'organisation ne peut pas se passer.
- **Exemple** : Les dossiers d'inscription des étudiants, le processus de validation des notes.
- **Distinction** : Se distingue de l'*actif support* qui est un moyen technique ou humain au service de l'actif essentiel (serveur, application, personnel).

### Actif support

- **Définition précise** : Ressource (technique, humaine ou organisationnelle) permettant le fonctionnement des actifs essentiels.
- **Explication simple** : Les moyens concrets qui font tourner les activités critiques.
- **Exemple** : Le serveur hébergeant l'application de gestion académique, le réseau local, les administrateurs systèmes.
- **Distinction** : Une défaillance d'un actif support peut compromettre un actif essentiel sans que l'actif essentiel lui-même soit directement attaqué.

### Appétence au risque (*Risk Appetite*)

- **Définition précise** : Nature et ampleur des risques qu'une organisation est disposée à prendre ou à conserver dans la poursuite de ses objectifs.
- **Explication simple** : Le niveau de risque que la direction juge acceptable de manière générale pour atteindre ses buts.
- **Exemple** : Une université peut avoir une faible appétence pour les risques affectant l'intégrité des notes, mais une appétence plus élevée pour les interruptions de services non critiques.
- **Distinction** : L'appétence est une orientation générale ; la *tolérance au risque* est l'exposition acceptable dans un contexte précis ; le *critère d'acceptation* est le seuil opérationnel de décision.

### Audit (de sécurité)

- **Définition précise** : Processus systématique, indépendant et documenté permettant d'obtenir des preuves objectives et de les évaluer au regard de critères définis (référence méthodologique : ISO 19011:2018).
- **Explication simple** : Un examen formel pour vérifier si les mesures de sécurité sont bien en place et efficaces.
- **Exemple** : Un audit de conformité vérifiant que les comptes administrateurs disposent effectivement du MFA actif, conformément à la PSSI.
- **Distinction** : L'audit est un constat objectif et ponctuel ; le *pilotage* est un suivi continu ; la *revue de direction* est un examen périodique de l'ensemble du SMSI.

### Authenticité

- **Définition précise** : Assurance qu'une entité ou une information est bien ce qu'elle prétend être.
- **Explication simple** : Pouvoir vérifier l'identité réelle de la source d'une information ou d'un utilisateur.
- **Exemple** : Lors de la validation électronique d'un relevé de notes, l'authenticité permet de vérifier l'identité de l'émetteur.
- **Distinction** : Propriété complémentaire de la triade CIA. L'authenticité porte sur l'identité ; la *non-répudiation* porte sur l'impossibilité de nier une action ; l'*intégrité* porte sur l'exactitude du contenu.

---

## B

### Basculement (*Failover*)

- **Définition précise** : Transfert du fonctionnement d'un service vers un environnement de secours après une défaillance ou une décision d'exploitation.
- **Explication simple** : Passer sur le système de secours quand le système principal tombe en panne.
- **Exemple** : Suite à la panne du moteur de traitement principal, le service bascule vers le site chaud de secours.
- **Distinction** : Le *failover* est le basculement vers le secours ; le *failback* est le retour au nominal après réparation du site principal.

### BIA (*Business Impact Analysis* — Analyse d'impact sur l'activité)

- **Définition précise** : Processus permettant d'analyser les conséquences d'une perturbation sur les activités d'une organisation au cours du temps, afin d'identifier les activités prioritaires et de définir les besoins de continuité et de reprise.
- **Explication simple** : Étude qui répond à la question « Que se passe-t-il si cette activité s'arrête, et à partir de quand c'est inacceptable ? ».
- **Exemple** : La BIA de FinanciaPay révèle que le traitement des paiements atteint un impact critique dès 4 heures d'interruption.
- **Distinction** : La BIA analyse les *conséquences d'une interruption* sans estimer sa probabilité. L'*évaluation des risques* analyse les *menaces, scénarios et vraisemblances*. Les deux sont complémentaires.

---

## C

### CIA (Triade)

- **Définition précise** : Acronyme désignant les trois propriétés fondamentales de la sécurité de l'information : Confidentiality (Confidentialité), Integrity (Intégrité), Availability (Disponibilité).
- **Explication simple** : Les trois piliers de la sécurité : qui peut accéder, l'information est-elle exacte, et est-elle disponible quand on en a besoin.
- **Exemple** : Un système de gestion des notes doit simultanément garantir la confidentialité (seuls les habilités consultent), l'intégrité (notes non modifiables sans autorisation) et la disponibilité (accessibles pendant les examens).
- **Distinction** : La triade CIA peut être complétée par l'authenticité, la traçabilité et la non-répudiation.

### CISO (*Chief Information Security Officer*)

- **Définition précise** : Appellation anglophone du Responsable de la Sécurité des Systèmes d'Information (RSSI).
- **Explication simple** : Le responsable de la coordination et du pilotage de la sécurité de l'information dans l'organisation.
- **Exemple** : Le CISO de l'université coordonne les activités de sécurité, conseille la direction et suit les risques.
- **Distinction** : Synonyme de RSSI dans le contexte francophone.

### COBIT 2019 (*Control Objectives for Information and Related Technologies*)

- **Définition précise** : Cadre de gouvernance et de management de l'information et des technologies de l'entreprise, développé par l'ISACA.
- **Explication simple** : Un référentiel qui relie la gouvernance IT aux objectifs de l'entreprise.
- **Exemple** : L'objectif APO12 « Managed Risk » de COBIT 2019 couvre la gestion des risques liés à l'IT.
- **Distinction** : COBIT couvre la gouvernance globale de l'IT (pas seulement la sécurité), là où ISO 27001 se concentre sur le SMSI. Les domaines sont : EDM (gouvernance), APO, BAI, DSS, MEA (management).

### Confidentialité

- **Définition précise** : Propriété garantissant que l'information n'est accessible ou divulguée qu'aux personnes, entités ou processus autorisés.
- **Explication simple** : Seuls ceux qui ont le droit de voir une information peuvent y accéder.
- **Exemple** : Seuls l'étudiant concerné et les agents habilités peuvent consulter un dossier administratif.
- **Distinction** : La confidentialité concerne l'*accès* à l'information ; l'*intégrité* concerne sa *modification* ; la *disponibilité* concerne son *accessibilité* dans le temps.

### Conformité

- **Définition précise** : Satisfaction aux exigences applicables à l'organisation, qu'elles soient légales, réglementaires, contractuelles ou internes.
- **Explication simple** : Respecter les règles auxquelles l'organisation est soumise.
- **Exemple** : Vérifier que la PSSI est effectivement appliquée et que les comptes à privilèges utilisent le MFA.
- **Distinction** : La conformité ne démontre pas, à elle seule, l'absence de vulnérabilités ou de risques résiduels. On peut être conforme et vulnérable.

### Continuité d'activité

- **Définition précise** : Capacité d'une organisation à poursuivre la fourniture de produits et de services à des niveaux acceptables prédéfinis après une perturbation.
- **Explication simple** : Pouvoir continuer à fonctionner, même en mode dégradé, quand un problème survient.
- **Exemple** : Lors d'une panne de la plateforme numérique, l'université prévoit un canal alternatif de communication et des supports pédagogiques accessibles par un autre moyen.
- **Distinction** : La continuité vise le maintien des activités prioritaires ; la *reprise* vise le rétablissement des services interrompus ; la *résilience* englobe anticipation, adaptation et récupération.

### Criticité

- **Définition précise** : Score conventionnel de risque résultant de l'évaluation combinée de la vraisemblance et de l'impact d'un scénario de risque (R = V × I).
- **Explication simple** : Un chiffre qui exprime à quel point un risque est grave et urgent à traiter.
- **Exemple** : Un scénario avec V=3 (élevée) et I=4 (critique) donne R=12, soit un niveau « critique — traitement urgent ».
- **Distinction** : La criticité d'un risque n'est pas la criticité d'un actif. La criticité d'un actif dépend des conséquences d'une atteinte à sa sécurité.

---

## D

### Disponibilité

- **Définition précise** : Propriété garantissant que l'information et les services associés sont accessibles et utilisables à la demande par les entités autorisées.
- **Explication simple** : Le système fonctionne et les données sont accessibles quand on en a besoin.
- **Exemple** : La plateforme pédagogique doit rester accessible aux étudiants pendant les périodes d'examen.
- **Distinction** : La disponibilité ne signifie pas la permanence absolue du service ; elle est définie par des niveaux acceptables (MTPD, RTO).

### DSI (Directeur / Direction des Systèmes d'Information)

- **Définition précise** : Responsable de l'exploitation du système d'information, du déploiement des moyens techniques et de la maintenance des services IT.
- **Explication simple** : Celui ou celle qui gère les systèmes informatiques au quotidien.
- **Exemple** : La DSI organise l'application des correctifs de sécurité sur les serveurs et assure la maintenance.
- **Distinction** : La DSI *exécute et maintient* les systèmes ; le RSSI *pilote et coordonne* la sécurité. Leurs responsabilités ne doivent pas se confondre pour éviter qu'un même acteur décide, exécute et contrôle.

---

## E

### EBIOS Risk Manager

- **Définition précise** : Méthode d'analyse des risques développée par l'ANSSI (Agence nationale de la sécurité des systèmes d'information, France), structurée en cinq ateliers.
- **Explication simple** : Une méthode française pour identifier et traiter les risques de sécurité, en construisant des scénarios d'attaque du stratégique à l'opérationnel.
- **Exemple** : L'Université Gamma utilise EBIOS RM pour analyser le risque d'extorsion via interruption des inscriptions par un cybercriminel exploitant l'accès distant du prestataire.
- **Distinction** : EBIOS RM se concentre sur les risques intentionnels et les scénarios d'attaque ; MEHARI adopte une approche par diagnostic des services de sécurité et distingue risque intrinsèque, actuel et futur.
- **Les 5 ateliers** : 1) Cadrage et socle de sécurité ; 2) Sources de risque ; 3) Scénarios stratégiques ; 4) Scénarios opérationnels ; 5) Traitement du risque.

### Événement perturbateur

- **Définition précise** : Événement susceptible d'affecter le fonctionnement normal d'une organisation ou la fourniture de ses services.
- **Explication simple** : Tout ce qui peut perturber le fonctionnement : panne, attaque, incendie, erreur humaine…
- **Exemple** : Une attaque par rançongiciel rendant le serveur académique indisponible.
- **Distinction** : Catégories principales : techniques (panne, défaillance réseau), cyber (rançongiciel, DDoS), physiques (incendie, inondation), humaines (erreur de configuration), externes (défaillance fournisseur).

### Événement redouté

- **Définition précise** : Atteinte possible à un objectif de sécurité (confidentialité, intégrité ou disponibilité) sur un actif essentiel.
- **Explication simple** : Ce que l'on craint qu'il arrive à un actif important.
- **Exemple** : « Divulgation non autorisée des données personnelles des étudiants » ou « Modification frauduleuse des notes ».
- **Distinction** : L'événement redouté décrit *ce qui pourrait arriver* ; le *scénario de risque* décrit *comment* cela pourrait arriver (menace + vulnérabilité + événement redouté + conséquences).

---

## F

### Failback (Retour au nominal)

- **Définition précise** : Opération consistant à revenir vers l'environnement principal après sa remise en état, suite à un basculement vers le secours.
- **Explication simple** : Revenir au système principal une fois qu'il est réparé.
- **Exemple** : Après rétablissement du site principal de FinanciaPay, le service est re-basculé depuis le site de secours.
- **Distinction** : Le failback peut lui-même introduire une interruption et doit être planifié et testé. Conditions : cause maîtrisée, infrastructure vérifiée, données réconciliées, procédure de retour préparée, validation technique et métier.

### Failover

- Voir **Basculement**.

### Fonctionnement dégradé

- **Définition précise** : Maintien de certaines fonctions à un niveau minimal acceptable, sans disposer de toutes les capacités habituelles.
- **Explication simple** : Continuer à fonctionner, mais avec des capacités réduites.
- **Exemple** : Limiter temporairement les fonctions non essentielles, différer certaines demandes, utiliser un canal alternatif.
- **Distinction** : Le fonctionnement dégradé doit préserver les exigences essentielles de sécurité, d'intégrité et de conformité.

---

## G

### Gouvernance (de la sécurité de l'information)

- **Définition précise** : Système par lequel une organisation oriente et surveille ses activités de sécurité afin qu'elles contribuent à ses objectifs et répondent aux attentes des parties prenantes.
- **Explication simple** : Le cadre de décision, de pilotage et de surveillance de la sécurité au plus haut niveau.
- **Exemple** : La direction approuve les orientations de sécurité, définit les autorités décisionnelles et examine périodiquement les résultats.
- **Distinction** : La gouvernance *oriente et surveille* ; le management *planifie et exécute*. Elles sont complémentaires mais distinctes. Trois fonctions : évaluer, orienter, surveiller.

---

## I

### Incident (de sécurité)

- **Définition précise** : Événement qui compromet la confidentialité, l'intégrité ou la disponibilité de l'information.
- **Explication simple** : Un problème de sécurité qui s'est effectivement produit.
- **Exemple** : L'accès non autorisé à la base de données des étudiants suite à l'exploitation d'un mot de passe faible.
- **Distinction** : Un incident ne devient pas nécessairement un *sinistre* (dommages importants) ni une *crise* (situation grave exigeant coordination et décisions exceptionnelles). L'activation du PCA dépend de la gravité.

### Indicateur (KPI / KRI / KCI)

- **Définition précise** : Mesure ou information structurée permettant de suivre un aspect du dispositif de sécurité et d'éclairer une décision.
- **Explication simple** : Un chiffre qui aide à savoir si la sécurité va bien ou non.
- **Exemple** : Taux de déploiement du MFA = (N_comptes couverts / N_comptes concernés) × 100.
- **Distinction** :
  - **KPI** (*Key Performance Indicator*) : suit la performance d'un processus (ex. : % d'actions correctives terminées dans les délais).
  - **KRI** (*Key Risk Indicator*) : signale l'évolution de l'exposition au risque (ex. : proportion de comptes privilégiés sans MFA).
  - **KCI** (*Key Control Indicator*) : suit le fonctionnement d'un contrôle (ex. : % de comptes effectivement couverts par le MFA).

### Intégrité

- **Définition précise** : Propriété visant à préserver l'exactitude et la complétude des informations et à empêcher leur modification non autorisée.
- **Explication simple** : Les données sont exactes et n'ont pas été altérées sans autorisation.
- **Exemple** : Une note enregistrée dans le système académique ne doit pas pouvoir être modifiée sans autorisation.
- **Distinction** : L'intégrité porte sur le *contenu* de l'information ; la *confidentialité* porte sur son *accès* ; l'*authenticité* porte sur l'*identité de la source*.

### ISO 22301

- **Définition précise** : Norme internationale spécifiant les exigences relatives à un système de management de la continuité d'activité (SMCA).
- **Explication simple** : La norme de référence pour organiser la continuité d'activité d'une organisation.
- **Exemple** : Une entreprise souhaitant certifier son dispositif de continuité d'activité s'appuie sur ISO 22301.
- **Distinction** : ISO 22301 traite de la continuité d'activité globale ; ISO/IEC 27031 traite spécifiquement de la préparation des TIC pour la continuité ; ISO/IEC 27001 traite du SMSI.

### ISO/IEC 27001

- **Définition précise** : Norme internationale spécifiant les exigences relatives à l'établissement, la mise en oeuvre, la maintenance et l'amélioration continue d'un système de management de la sécurité de l'information (SMSI).
- **Explication simple** : La norme qui dit *ce qu'il faut faire* pour mettre en place un SMSI, avec possibilité de certification.
- **Exemple** : L'université UniNova souhaite structurer son SMSI : elle utilise ISO 27001 pour définir les exigences.
- **Distinction** : ISO 27001 fixe les *exigences* (obligation) ; ISO 27002 fournit les *recommandations* sur les contrôles (guide). Utiliser ISO 27001 ne signifie pas être certifié : la certification suppose un audit externe.

### ISO/IEC 27002

- **Définition précise** : Norme internationale fournissant des recommandations pour les mesures de sécurité de l'information, organisées en quatre catégories : organisationnelles, humaines, physiques et technologiques.
- **Explication simple** : Le catalogue de bonnes pratiques qui aide à choisir et mettre en oeuvre les contrôles de sécurité.
- **Exemple** : Pour répondre à une exigence ISO 27001 sur le contrôle d'accès, l'organisation consulte ISO 27002 pour les recommandations concrètes.
- **Distinction** : ISO 27002 *guide le choix* des mesures ; ISO 27001 *définit ce qui est exigé*.

### ISO/IEC 27005

- **Définition précise** : Norme internationale fournissant des recommandations pour la gestion des risques liés à la sécurité de l'information, en cohérence avec le SMSI.
- **Explication simple** : Le guide pour organiser l'analyse et le traitement des risques de sécurité de l'information.
- **Exemple** : L'Université Beta utilise ISO 27005 pour formaliser son registre des risques et définir les critères d'évaluation.
- **Distinction** : ISO 27005 est une norme de *recommandations* (pas d'exigences), elle n'impose ni formule de calcul unique ni matrice universelle. Elle guide le processus : contexte → appréciation → traitement → surveillance.

### ISO/IEC 27014

- **Définition précise** : Norme internationale fournissant des recommandations pour la gouvernance de la sécurité de l'information, adressée aux instances dirigeantes.
- **Explication simple** : La norme qui dit comment les dirigeants doivent orienter et surveiller la sécurité.
- **Exemple** : ISO 27014 recommande de relier la sécurité aux objectifs stratégiques de l'organisation et de définir les attentes en matière de responsabilité.
- **Distinction** : ISO 27014 traite de *gouvernance* (orientation, surveillance) ; ISO 27001 traite de *management* (mise en oeuvre, exploitation du SMSI).

### ISO 31000

- **Définition précise** : Norme internationale établissant les principes et lignes directrices de management des risques, tous domaines confondus.
- **Explication simple** : Le cadre général de gestion des risques, applicable à tout type de risque (pas seulement la sécurité informatique).
- **Exemple** : Les principes d'ISO 31000 (approche structurée, prise en compte du contexte, amélioration continue) inspirent ISO 27005.
- **Distinction** : ISO 31000 est généraliste ; ISO 27005 est spécialisée pour les risques de sécurité de l'information.

---

## K

### KCI / KPI / KRI

- Voir **Indicateur**.

---

## M

### Management de la sécurité (de l'information)

- **Définition précise** : Ensemble des activités consistant à organiser, diriger, maîtriser et améliorer les activités destinées à protéger l'information.
- **Explication simple** : Planifier, mettre en oeuvre et améliorer la sécurité au quotidien.
- **Exemple** : Définir des objectifs de sécurité, identifier les risques, attribuer les responsabilités, déployer les mesures de protection, évaluer et améliorer.
- **Distinction** : Le management *exécute* ; la gouvernance *oriente et surveille*. La technique fournit les moyens ; le management définit les objectifs, les priorités et les responsabilités.

### Matrice RACI

- **Définition précise** : Outil organisationnel permettant d'associer des activités aux différents acteurs impliqués dans leur réalisation, en clarifiant quatre rôles : Responsible, Accountable, Consulted, Informed.
- **Explication simple** : Un tableau qui dit qui fait quoi pour chaque activité.
- **Exemple** :

| Activité | DG | RSSI | DSI | Métier |
|---|---|---|---|---|
| Approuver les orientations | A | R | C | C |
| Déployer une mesure technique | I | C | A/R | C |

- **Distinction** :
  - **R** (*Responsible*) : réalise l'activité.
  - **A** (*Accountable*) : répond du résultat et détient l'autorité d'approbation. Il ne doit y avoir qu'un seul A par activité.
  - **C** (*Consulted*) : apporte son avis avant la décision ou l'exécution.
  - **I** (*Informed*) : reçoit les informations pertinentes.

### Matrice de risques

- **Définition précise** : Représentation tabulaire croisant les niveaux de vraisemblance et d'impact pour positionner les risques et déterminer leur niveau de criticité.
- **Explication simple** : Un tableau à double entrée (vraisemblance × impact) qui visualise la gravité des risques.
- **Exemple** : Matrice 4×4 où V (1-4) en ordonnée et I (1-4) en abscisse, les cases colorées indiquant les zones faible (vert), modérée (jaune), élevée (orange), critique (rouge).
- **Distinction** : La matrice fournit un score conventionnel de criticité (R = V × I), pas une mesure de probabilité ou de perte financière.

### MEHARI (*Méthode Harmonisée d'Analyse de Risques*)

- **Définition précise** : Méthode d'analyse des risques développée par le CLUSIF (Club de la Sécurité de l'Information Français), fondée sur un diagnostic des services de sécurité et la distinction entre risque intrinsèque, risque actuel et risque futur.
- **Explication simple** : Une méthode qui évalue la qualité des mesures de sécurité existantes pour déterminer le niveau réel de risque.
- **Exemple** : AlphaCommerce utilise MEHARI pour diagnostiquer ses services de sécurité (authentification, habilitations, journalisation, sauvegardes) et évaluer le risque actuel de divulgation de données clients.
- **Distinction** : MEHARI part du diagnostic des *services de sécurité existants* ; EBIOS RM part des *scénarios d'attaque intentionnels*. MEHARI distingue les fonctions des mesures : dissuasion, prévention, confinement, palliation.

### Menace

- **Définition précise** : Cause potentielle d'un événement susceptible de porter atteinte à la sécurité d'un système d'information.
- **Explication simple** : Ce qui *pourrait* causer un problème de sécurité.
- **Exemple** : Un cybercriminel cherchant à accéder aux notes des étudiants, un rançongiciel, une catastrophe naturelle.
- **Distinction** : La menace est la *cause potentielle* ; la vulnérabilité est la *faiblesse exploitable* ; le risque est la *combinaison* menace + vulnérabilité + conséquences. Origines : techniques, humaines, naturelles.

### MTPD (*Maximum Tolerable Period of Disruption*)

- **Définition précise** : Durée au-delà de laquelle les impacts d'une interruption deviennent inacceptables pour l'organisation.
- **Explication simple** : Le temps maximum pendant lequel l'organisation peut supporter l'arrêt d'une activité.
- **Exemple** : FinanciaPay considère que l'interruption du traitement des paiements devient inacceptable après 4 heures → MTPD = 4 h.
- **Distinction** : Le MTPD exprime une *limite métier* d'acceptabilité, pas la durée réelle de restauration. Le RTO doit être inférieur au MTPD (RTO < MTPD).

---

## N

### NIST CSF 2.0 (*Cybersecurity Framework*)

- **Définition précise** : Cadre de référence développé par le NIST (National Institute of Standards and Technology, États-Unis) proposant une structure de résultats permettant aux organisations de comprendre, gérer et communiquer sur leurs efforts de cybersécurité.
- **Explication simple** : Un cadre américain qui organise la cybersécurité en six grandes fonctions.
- **Exemple** : L'université utilise le NIST CSF 2.0 pour présenter une vision synthétique de ses résultats de cybersécurité à la direction.
- **Distinction** : Le NIST CSF 2.0 n'est pas une norme d'exigences et ne mène pas à une certification. Il structure les résultats autour de 6 fonctions : **Govern**, Identify, Protect, Detect, Respond, Recover. La fonction GOVERN (ajoutée en v2.0) couvre la dimension organisationnelle et décisionnelle.

### Non-conformité

- **Définition précise** : Non-satisfaction d'une exigence applicable à l'organisation.
- **Explication simple** : Une règle qui n'est pas respectée.
- **Exemple** : L'exigence de revue trimestrielle des droits d'accès privilégiés n'a pas été réalisée au dernier trimestre.
- **Distinction** : Corriger un écart ponctuel n'élimine pas nécessairement la cause de la non-conformité. Les actions correctives doivent viser la cause racine.

### Non-répudiation

- **Définition précise** : Capacité à fournir des preuves empêchant une partie de nier une action effectuée.
- **Explication simple** : Pouvoir prouver qu'une personne a bien fait ce qu'elle a fait, sans qu'elle puisse le nier.
- **Exemple** : La validation électronique d'un relevé de notes fournit des preuves de la validation effectuée.
- **Distinction** : Propriété complémentaire de la triade CIA, liée à la traçabilité et à l'authenticité.

---

## P

### PCA (Plan de Continuité d'Activité)

- **Définition précise** : Ensemble des procédures et informations documentées permettant à une organisation de répondre à une perturbation, de poursuivre ses activités prioritaires et d'organiser leur rétablissement.
- **Explication simple** : Le plan qui dit comment continuer à fonctionner malgré un incident majeur.
- **Exemple** : Le PCA de l'université prévoit de continuer les inscriptions via une procédure temporaire manuelle en cas de panne de la plateforme.
- **Distinction** : Le PCA est orienté *métier et organisationnel* (maintien des activités) ; le PRA est orienté *technique* (restauration des systèmes informatiques). Le PRA soutient le PCA.

### Plan de traitement des risques

- **Définition précise** : Document précisant les risques concernés, les mesures retenues, les responsables de leur mise en oeuvre, les ressources, les échéances et les modalités de vérification de l'efficacité.
- **Explication simple** : Le plan d'action qui dit quelles mesures appliquer, par qui et quand, pour réduire les risques.
- **Exemple** : Pour R1 (compromission du compte admin), le plan prévoit : activer la MFA (responsable IAM, 30 jours), et vérifier l'authentification et les journaux.
- **Distinction** : Le plan de traitement découle de l'évaluation des risques et précède l'acceptation des risques résiduels.

### PRA (Plan de Reprise d'Activité)

- **Définition précise** : Ensemble des procédures décrivant les moyens nécessaires pour restaurer les systèmes, les applications, les données et les infrastructures après une interruption.
- **Explication simple** : Le plan technique qui dit comment remettre les systèmes en marche après une panne.
- **Exemple** : Le PRA prévoit de restaurer la base de données depuis les sauvegardes, redémarrer les applications critiques et valider le retour au fonctionnement attendu.
- **Distinction** : Le PRA est principalement *technique* ; le PCA est *métier et organisationnel*. Le PRA est un dispositif de soutien au PCA lorsque les systèmes numériques sont concernés.

### Probabilité

- **Définition précise** : Estimation numérique de la possibilité qu'un scénario de risque se réalise sur un horizon temporel défini (approche quantitative).
- **Explication simple** : Les chances chiffrées qu'un événement se produise (valeur entre 0 et 1).
- **Exemple** : Probabilité annuelle de panne d'un serveur estimée à 0,20 (20 %).
- **Distinction** : La probabilité est une estimation *quantitative* fondée sur des données historiques ou statistiques ; la *vraisemblance* est une appréciation *semi-quantitative* fondée sur le jugement d'experts. On utilise la vraisemblance quand les données quantitatives fiables ne sont pas disponibles.

### Propriétaire d'actif

- **Définition précise** : Personne ou entité chargée de définir les besoins de protection d'un actif sous sa responsabilité, de participer à sa classification et d'autoriser certains usages ou accès.
- **Explication simple** : Celui qui est responsable de la sécurité d'un actif donné.
- **Exemple** : Le responsable de la scolarité est propriétaire des données d'inscription des étudiants.
- **Distinction** : Le propriétaire d'un actif n'est pas nécessairement son administrateur technique ni son propriétaire juridique.

### PSSI (Politique de Sécurité des Systèmes d'Information)

- **Définition précise** : Document de référence qui formalise les orientations, les principes et les exigences générales de sécurité applicables au système d'information d'une organisation.
- **Explication simple** : Le document officiel qui dit les règles de sécurité de l'organisation.
- **Exemple** : La PSSI de l'université UniNova fixe l'obligation d'authentification multifacteur pour les comptes à privilèges.
- **Distinction** : La PSSI fixe un *cadre de référence* ; elle ne constitue pas, à elle seule, un dispositif opérationnel de sécurité. Ses exigences doivent être claires, applicables, vérifiables, attribuables et cohérentes. Elle doit être approuvée par une autorité compétente.

---

## R

### Redondance

- **Définition précise** : Disposition consistant à prévoir des ressources supplémentaires ou alternatives capables de soutenir un service lorsqu'un composant devient indisponible.
- **Explication simple** : Avoir des composants en double pour prendre le relais en cas de panne.
- **Exemple** : Deux alimentations électriques indépendantes, plusieurs liens réseau, serveurs applicatifs redondants.
- **Distinction** : La redondance mal conçue peut conserver des points uniques de défaillance ou des dépendances communes. Types d'architectures : *actif-actif* (plusieurs instances participent simultanément) et *actif-passif* (une instance attend en secours).

### Référentiel

- **Définition précise** : Ensemble structuré de principes, d'exigences, de recommandations ou de pratiques permettant d'organiser et d'évaluer une activité.
- **Explication simple** : Un cadre de référence qui dit comment faire les choses.
- **Exemple** : ISO 27001, NIST CSF 2.0, COBIT 2019 sont des référentiels.
- **Distinction** : Tous les référentiels ne sont pas des normes (certains sont des cadres ou des guides). Tous ne mènent pas à une certification.

### Registre des risques

- **Définition précise** : Document compilant les risques identifiés, leurs scénarios, les scores de vraisemblance et d'impact, le niveau de criticité, les décisions de traitement et le suivi.
- **Explication simple** : Le tableau récapitulatif de tous les risques identifiés et de leur état.
- **Exemple** : Registre contenant R1 (V=3, I=3, R=9, niveau élevé, traitement prioritaire), R2 (V=2, I=4, R=8, élevé)…
- **Distinction** : Le registre des risques est un outil de suivi vivant qui doit être mis à jour lors de changements.

### Réplication

- **Définition précise** : Maintien de copies synchronisées ou quasi synchronisées des données sur un ou plusieurs emplacements.
- **Explication simple** : Copier les données en temps réel (ou presque) vers un autre endroit.
- **Exemple** : Réplication de la base transactionnelle de FinanciaPay vers le site de secours.
- **Distinction** :
  - **Synchrone** : confirmation après validation sur toutes les copies, perte de données fortement réduite, mais latence et coût de coordination élevés.
  - **Asynchrone** : propagation avec un décalage possible, les modifications non répliquées peuvent être perdues, mais moins de contraintes de latence.
  - La réplication ne remplace pas les *sauvegardes indépendantes* : elle peut propager des corruptions ou des suppressions malveillantes.

### Résilience

- **Définition précise** : Capacité d'une organisation à anticiper les perturbations, à y répondre, à s'y adapter et à préserver ou rétablir ses fonctions essentielles.
- **Explication simple** : La capacité à encaisser un choc et à s'en remettre.
- **Exemple** : Une organisation résiliente dispose d'un PCA, d'un PRA, de tests réguliers et d'une capacité d'adaptation face à des situations imprévues.
- **Distinction** : La résilience englobe la continuité (maintien) et la reprise (rétablissement), mais ajoute l'anticipation et l'adaptation.

### Risque (informatique)

- **Définition précise** : Effet potentiel de l'incertitude sur les objectifs d'une organisation, en lien avec la sécurité de son système d'information.
- **Explication simple** : La possibilité qu'un événement indésirable se produise et affecte l'organisation.
- **Exemple** : Le risque qu'un rançongiciel rende indisponible la plateforme de gestion des inscriptions.
- **Distinction** : Un risque décrit un événement *incertain* et ses conséquences *potentielles*. Il ne signifie pas qu'un incident s'est déjà produit.

### Risque inhérent

- **Définition précise** : Niveau de risque évalué avant la prise en compte des mesures de mitigation destinées à le maîtriser.
- **Explication simple** : Le risque « brut », sans tenir compte des protections en place.
- **Exemple** : Sans MFA, sans surveillance des connexions : le risque de compromission du compte admin est intrinsèquement élevé.
- **Distinction** : Le risque inhérent précède les mesures ; le *risque résiduel* est ce qui subsiste après leur mise en oeuvre.

### Risque résiduel

- **Définition précise** : Niveau de risque qui subsiste après la prise en compte des mesures de sécurité effectivement en place.
- **Explication simple** : Le risque qui reste même après avoir mis des protections.
- **Exemple** : Après activation du MFA et surveillance des accès, il subsiste un risque résiduel de compromission (ex. : attaque ciblée sophistiquée).
- **Distinction** : Le risque résiduel n'est pas nécessairement nul. Il doit être comparé aux critères d'acceptabilité et faire l'objet d'une décision formelle (acceptation, traitement complémentaire, escalade).

### RPO (*Recovery Point Objective*)

- **Définition précise** : Point dans le temps jusqu'auquel les données doivent être restaurées après une interruption. Il exprime la perte temporelle maximale de données que l'organisation prévoit de pouvoir tolérer.
- **Explication simple** : Combien de données (en durée) peut-on se permettre de perdre ?
- **Exemple** : RPO = 15 minutes signifie que la stratégie de sauvegarde doit permettre de restaurer les données à un point situé au maximum 15 minutes avant l'interruption.
- **Distinction** : Le RPO concerne les *données* (perte acceptable) ; le RTO concerne le *service* (délai de reprise). Un RPO de 15 minutes ne signifie pas que le service sera rétabli en 15 minutes.

### RSSI (Responsable de la Sécurité des Systèmes d'Information)

- **Définition précise** : Responsable du pilotage et de la coordination de la sécurité de l'information au sein de l'organisation.
- **Explication simple** : Le chef d'orchestre de la sécurité informatique.
- **Exemple** : Le RSSI conseille la direction, coordonne les activités de sécurité, suit les risques et les incidents, et propose des améliorations.
- **Distinction** : Le RSSI *pilote et coordonne* la sécurité ; la DSI *exécute et maintient* les systèmes. Le RSSI ne doit pas être automatiquement considéré comme l'autorité d'acceptation de tous les risques.

### RTO (*Recovery Time Objective*)

- **Définition précise** : Délai cible après une perturbation dans lequel une activité, un produit, un service ou une ressource doit être repris à un niveau minimal acceptable.
- **Explication simple** : En combien de temps faut-il remettre le service en marche ?
- **Exemple** : RTO = 2 heures pour le traitement des paiements de FinanciaPay.
- **Distinction** : Le RTO est un *objectif* de délai, pas une garantie. Il doit être inférieur au MTPD (RTO < MTPD) pour laisser une marge face aux imprévus.

---

## S

### Sauvegarde

- **Définition précise** : Copie de données ou de configurations conservée afin de permettre leur récupération après un incident.
- **Explication simple** : Une copie de secours des données.
- **Exemple** : Sauvegarde quotidienne de la base de données des notes.
- **Distinction** : Types de sauvegarde :
  - **Complète** : copie de l'ensemble des données sélectionnées.
  - **Incrémentale** : copie des modifications depuis la dernière sauvegarde *pertinente* (complète ou incrémentale).
  - **Différentielle** : copie des modifications depuis la dernière sauvegarde *complète*.
  - **Hors ligne / isolée** : copie protégée contre les compromissions du système principal.
  - **Règle 3-2-1** : 3 copies des données, 2 types de supports, 1 copie hors site.
  - Une sauvegarde n'est utile que si elle est récupérable, cohérente et régulièrement testée.

### Scénario de risque

- **Définition précise** : Description structurée d'un enchaînement menace → vulnérabilité → événement redouté → conséquences, affectant un actif identifié.
- **Explication simple** : L'histoire complète de comment un risque peut se concrétiser.
- **Exemple** : Un attaquant (menace) exploite un mot de passe faible (vulnérabilité) pour compromettre le compte administrateur (événement redouté), entraînant la divulgation de données personnelles (conséquence).

### Séparation des fonctions (*Segregation of Duties — SoD*)

- **Définition précise** : Principe visant à limiter les conflits d'intérêts et les risques associés à une concentration excessive des pouvoirs, en séparant les fonctions de décision, d'exécution et de contrôle.
- **Explication simple** : Éviter qu'une même personne décide, fasse et vérifie.
- **Exemple** : L'administrateur qui change les configurations ne devrait pas être celui qui valide seul ses propres changements.
- **Distinction** : Dans les petites organisations, la séparation stricte peut être difficile ; des contrôles compensatoires peuvent être nécessaires.

### SI (Système d'Information)

- **Définition précise** : Ensemble organisé de ressources permettant de collecter, traiter, stocker et diffuser des informations au sein d'une organisation.
- **Explication simple** : Tout ce qui sert à gérer l'information dans l'organisation : données, logiciels, matériels, personnes et processus.
- **Exemple** : Le SI universitaire gère les inscriptions, les notes, les emplois du temps et les cours en ligne.
- **Distinction** : Le SI comprend quatre composantes : informations, technologies, personnes, processus. Il ne se réduit pas au seul parc informatique.

### Site de secours

- **Définition précise** : Infrastructure de remplacement prévue pour héberger les services en cas d'indisponibilité du site principal.
- **Explication simple** : Un endroit de remplacement préparé pour reprendre les opérations.
- **Distinction** : Trois catégories indicatives :
  - **Froid** : ressources à installer ou configurer, reprise généralement longue, coût faible.
  - **Tiède** : ressources partiellement préparées, reprise intermédiaire, coût intermédiaire.
  - **Chaud** : ressources largement opérationnelles, reprise potentiellement rapide, coût élevé.
  - Le délai réel dépend aussi des équipes, des données et des procédures.

### SMSI (Système de Management de la Sécurité de l'Information)

- **Définition précise** : Ensemble des politiques, processus, procédures, ressources et responsabilités permettant de gérer la sécurité de l'information de manière structurée et continue, conformément à ISO/IEC 27001.
- **Explication simple** : Le système organisé pour gérer la sécurité de l'information dans la durée.
- **Exemple** : Le SMSI de l'université comprend la PSSI, les procédures de gestion des accès, le registre des risques, les audits et la revue de direction.
- **Distinction** : Le SMSI est le cadre de management au sens d'ISO 27001 ; la PSSI en est un composant documentaire.

### SSI (Sécurité des Systèmes d'Information)

- **Définition précise** : Protection globale du système d'information, couvrant les technologies, les personnes et les processus.
- **Explication simple** : La sécurité de tout ce qui compose le SI.
- **Exemple** : La SSI d'une université couvre la protection des serveurs, des applications, des données, mais aussi la formation des utilisateurs et les procédures.
- **Distinction** : La SSI est plus large que la *sécurité informatique* (protection des matériels, logiciels, réseaux) et fait partie de la *sécurité de l'information* (protection de l'information quel que soit son support).

---

## T

### Tableau de bord (de sécurité)

- **Définition précise** : Regroupement d'indicateurs sélectionnés afin de présenter une vision synthétique de la situation de sécurité et des points nécessitant une décision.
- **Explication simple** : Le récapitulatif visuel des indicateurs de sécurité pour les décideurs.
- **Exemple** : Tableau de bord de UniNova : Couverture MFA = 92% (cible 100%), Revues des accès à échéance = 75% (cible 95%), Actions correctives dans les délais = 80% (cible 90%).
- **Distinction** : Le tableau de bord doit être adapté aux destinataires (équipes techniques, RSSI/DSI, direction) et faciliter la décision, pas simplement accumuler des données.

### Tolérance au risque

- **Définition précise** : Variation ou exposition que l'organisation accepte dans un contexte déterminé, selon le cadre de référence retenu.
- **Explication simple** : La marge de manoeuvre acceptée autour de l'appétence au risque.
- **Exemple** : L'appétence au risque est « faible » pour l'intégrité des notes ; la tolérance pourrait être « aucune modification non tracée autorisée ».
- **Distinction** : L'appétence est une orientation générale ; la tolérance est une déclinaison opérationnelle dans un contexte précis.

### Traçabilité

- **Définition précise** : Capacité à reconstituer les actions et événements survenus sur un système.
- **Explication simple** : Pouvoir retracer qui a fait quoi et quand.
- **Exemple** : Les journaux de connexion permettent de retracer les accès au compte administrateur.
- **Distinction** : La traçabilité est un moyen de preuve et de contrôle ; elle soutient l'authenticité et la non-répudiation.

---

## V

### Vraisemblance

- **Définition précise** : Appréciation de la possibilité qu'un scénario de risque se réalise, exprimée par des niveaux qualitatifs ou des scores (approche semi-quantitative).
- **Explication simple** : À quel point un scénario de risque est plausible, sur une échelle qualitative.
- **Exemple** : Vraisemblance = 3 (élevée) pour la compromission d'un compte protégé par un mot de passe faible.
- **Distinction** : La vraisemblance (approche semi-quantitative, scores 1-4) se distingue de la probabilité (approche quantitative, valeur entre 0 et 1). On privilégie la vraisemblance quand les données historiques fiables ne sont pas disponibles.
- **Échelle du cours** : 1 = faible (peu plausible), 2 = modérée (plausible sous conditions), 3 = élevée (plausible avec conditions favorables), 4 = très élevée (fortement plausible).

### Vulnérabilité

- **Définition précise** : Faiblesse d'un actif ou d'une mesure de protection pouvant être exploitée par une menace.
- **Explication simple** : Un point faible dans la défense.
- **Exemple** : Mot de passe faible sur un compte administrateur, absence de MFA, sauvegardes non testées, serveurs non mis à jour.
- **Distinction** : La vulnérabilité est une *faiblesse* ; la menace est une *cause potentielle* d'exploitation ; le risque est la *combinaison* des deux avec ses conséquences. Une vulnérabilité sans menace ne constitue pas un risque immédiat, mais reste un point à corriger.

---

> *Ce glossaire est basé sur les supports de cours du Dr. Babacar MBAYE (Université Alioune Diop, 2026-2027). Les définitions sont des synthèses pédagogiques et ne constituent pas des reproductions normatives officielles.*
