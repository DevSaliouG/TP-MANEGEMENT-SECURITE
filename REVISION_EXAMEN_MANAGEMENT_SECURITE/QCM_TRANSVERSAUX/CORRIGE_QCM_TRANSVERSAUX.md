# Corrigé détaillé — QCM Transversaux

---

**Question 1**
Réponse : C
Explication : L'acceptation d'un risque résiduel doit relever d'une autorité habilitée, dans les limites de sa délégation. Lorsque le niveau dépasse les limites du RSSI, la décision remonte à la direction générale.
Pourquoi les autres sont incorrectes :
- A) Le RSSI conseille et coordonne, mais n'a pas nécessairement l'autorité d'acceptation pour tous les risques.
- B) La DSI gère les moyens techniques, pas les décisions d'acceptation de risque dépassant sa délégation.
- D) Le comité de sécurité peut formuler des recommandations, mais c'est l'autorité habilitée qui décide.
Concept : Gouvernance des risques — autorité d'acceptation.

---

**Question 2**
Réponse : B
Explication : ISO/IEC 27014 fournit des recommandations pour la gouvernance de la sécurité de l'information, notamment à l'attention des instances dirigeantes.
Pourquoi les autres sont incorrectes :
- A) ISO/IEC 27002 traite des contrôles de sécurité, pas de la surveillance par la direction.
- C) NIST CSF 2.0 structure les résultats de cybersécurité, ce n'est pas spécifiquement un guide de gouvernance par la direction.
- D) ISO/IEC 27001 fixe les exigences du SMSI, pas spécifiquement la surveillance dirigeante.
Concept : Référentiels et normes — ISO/IEC 27014.

---

**Question 3**
Réponse : C
Explication : La BIA analyse les conséquences d'une interruption au cours du temps, sans nécessiter d'estimer la probabilité de l'événement perturbateur. L'évaluation des risques porte sur les menaces, la vraisemblance et les conséquences.
Pourquoi les autres sont incorrectes :
- A) et B) La BIA ne s'intéresse pas aux menaces ni aux scénarios d'attaque.
- D) La BIA complète l'évaluation des risques mais ne la remplace pas.
Concept : BIA vs évaluation des risques.

---

**Question 4**
Réponse : B
Explication : L'atelier 2 d'EBIOS RM identifie les sources de risque et leurs objectifs visés, formant des couples SR/OV.
Pourquoi les autres sont incorrectes :
- A) L'atelier 1 définit le cadrage et le socle de sécurité.
- C) L'atelier 3 construit les scénarios stratégiques.
- D) L'atelier 4 décrit les scénarios opérationnels (étapes techniques).
Concept : EBIOS Risk Manager — 5 ateliers.

---

**Question 5**
Réponse : C
Explication : Le chiffrement des fichiers altère leur intégrité (les données ne sont plus dans leur état original) et rend la plateforme inaccessible (disponibilité). La confidentialité n'est pas nécessairement compromise si les données ne sont pas exfiltrées.
Pourquoi les autres sont incorrectes :
- A) et B) Chacune est incomplète.
- D) Rien n'indique une exfiltration des données (compromission de confidentialité).
Concept : Triade CIA — rançongiciel.

---

**Question 6**
Réponse : B
Explication : La proportion de comptes privilégiés sans MFA signale une évolution de l'exposition au risque, ce qui correspond à un KRI (Key Risk Indicator).
Pourquoi les autres sont incorrectes :
- A) Un KPI suit la performance d'un processus, pas l'exposition au risque.
- C) Un KCI suit l'état d'un contrôle effectivement déployé (ex. : % de comptes couverts par MFA).
- D) C'est un indicateur de risque, pas de conformité PSSI en tant que tel.
Concept : KPI, KRI, KCI — pilotage de la sécurité.

---

**Question 7**
Réponse : C
Explication : ISO/IEC 27005:2022 fournit des recommandations pour la gestion des risques liés à la sécurité de l'information, sans imposer de formule unique ni de matrice universelle.
Pourquoi les autres sont incorrectes :
- A) La norme laisse le choix de la méthode d'analyse.
- B) C'est ISO/IEC 27001 qui définit les exigences du SMSI.
- D) C'est ISO/IEC 27002 qui traite des contrôles.
Concept : ISO/IEC 27005 — positionnement.

---

**Question 8**
Réponse : C
Explication : Le RTO doit être strictement inférieur au MTPD (RTO < MTPD) pour laisser une marge. Avec MTPD = 4 h, un RTO de 1 h est cohérent.
Pourquoi les autres sont incorrectes :
- A) RTO = MTPD ne laisse aucune marge.
- B) et D) RTO > MTPD : la reprise surviendrait après que les impacts soient devenus inacceptables.
Concept : Relation MTPD > RTO.

---

**Question 9**
Réponse : C
Explication : « Accountable » désigne l'acteur qui répond du résultat et détient l'autorité d'approbation. Il ne réalise pas nécessairement l'activité.
Pourquoi les autres sont incorrectes :
- A) C'est le rôle R (Responsible).
- B) C'est le rôle I (Informed).
- D) C'est le rôle C (Consulted).
Concept : Matrice RACI.

---

**Question 10**
Réponses : A et C
Explication : Réduire = diminuer vraisemblance/conséquences. Transférer = faire supporter une partie par un tiers (ex. : cyberassurance).
Pourquoi les autres sont incorrectes :
- B) Accepter le risque n'est pas « ignorer » ; c'est une décision formelle, autorisée et documentée.
- D) Éviter le risque = supprimer la situation à l'origine du risque, pas renforcer les contrôles (ce serait réduire).
Concept : Options de traitement du risque.

---

**Question 11**
Réponse : C
Explication : Cette formulation est claire, applicable, vérifiable et attribuable (elle précise quels comptes, quelle mesure).
Pourquoi les autres sont incorrectes :
- A) « bien sécurisés » est vague et non vérifiable.
- B) « importantes » et « régulièrement » sont imprécis.
- D) « rapidement » et « personnes concernées » manquent de précision.
Concept : PSSI — critères de qualité d'une exigence.

---

**Question 12**
Réponse : B
Explication : EBIOS RM est centrée sur les menaces intentionnelles, les scénarios stratégiques/opérationnels et l'écosystème. MEHARI évalue les services de sécurité existants et leur efficacité.
Pourquoi les autres sont incorrectes :
- A) Les deux approches sont essentiellement qualitatives.
- C) Les deux peuvent s'appliquer à tout type d'organisation.
- D) EBIOS RM est une méthode de l'ANSSI, MEHARI du CLUSIF ; aucune n'est ISO ou NIST.
Concept : Comparaison EBIOS RM vs MEHARI.

---

**Question 13**
Réponse : B
Explication : R = V × I = 3 × 4 = 12. Selon les seuils du cours, 12-16 = critique, traitement urgent.
Pourquoi les autres sont incorrectes :
- A) Le calcul est multiplicatif, pas additif.
- C) 12 est dans la zone critique, pas élevé.
- D) R = 3 × 4 = 12, pas 16.
Concept : Calcul de criticité — matrice et seuils.

---

**Question 14**
Réponse : C
Explication : La gouvernance fixe les orientations, oriente et surveille les résultats. Le management planifie, met en œuvre et contrôle les activités opérationnelles.
Pourquoi les autres sont incorrectes :
- A) et B) Inversent les rôles.
- D) Ce sont deux fonctions distinctes et complémentaires.
Concept : Gouvernance vs management.

---

**Question 15**
Réponse : B
Explication : Le PCA maintient les activités prioritaires à un niveau de service acceptable malgré une perturbation. Le PRA informatique rétablit les services IT interrompus.
Pourquoi les autres sont incorrectes :
- A) Inverse les définitions.
- C) Le PCA est organisationnel, le PRA est principalement technique.
- D) Le PCA peut s'activer pour des perturbations majeures, pas seulement mineures.
Concept : PCA vs PRA — différences fondamentales.

---

**Question 16**
Réponse : B
Explication : La modification non autorisée des notes = modification (catégorie d'attaque) portant atteinte à l'intégrité.
Pourquoi les autres sont incorrectes :
- A) Interception = accès non autorisé à l'information (confidentialité).
- C) Interruption = blocage de l'accès (disponibilité).
- D) Fabrication = introduction de fausses données dans le système (intégrité/authenticité).
Concept : Classification des attaques et propriétés CIA.

---

**Question 17**
Réponses : A et C
Explication : ISO 27001 spécifie les exigences du SMSI et permet la certification par un organisme accrédité.
Pourquoi les autres sont incorrectes :
- B) C'est ISO/IEC 27002 qui traite des recommandations relatives aux contrôles.
- D) ISO 27001 n'impose aucune méthode d'analyse de risques particulière.
Concept : ISO/IEC 27001 — SMSI et certification.

---

**Question 18**
Réponse : C
Explication : Un RPO de 15 min exige que la perte maximale de données ne dépasse pas 15 minutes. La réplication asynchrone avec un décalage inférieur à 15 minutes est la plus adaptée.
Pourquoi les autres sont incorrectes :
- A) Sauvegarde quotidienne → RPO de 24 h.
- B) Sauvegarde horaire → RPO de 1 h.
- D) Sauvegarde hebdomadaire → RPO de 7 jours.
Concept : RPO et stratégie de protection des données.

---

**Question 19**
Réponse : C
Explication : Le confinement vise à contenir l'incident en cours et limiter sa propagation (ex. : isoler un segment réseau compromis).
Pourquoi les autres sont incorrectes :
- A) Dissuasion = décourager l'attaquant avant l'incident.
- B) Prévention = empêcher l'incident de se produire.
- D) Palliation = limiter les conséquences et assurer la reprise après l'incident.
Concept : MEHARI — fonctions des mesures de sécurité.

---

**Question 20**
Réponse : B
Explication : Les actifs essentiels (ex. : données étudiants) dépendent d'actifs supports (ex. : serveurs). La défaillance d'un actif support peut compromettre un actif essentiel.
Pourquoi les autres sont incorrectes :
- A) Les actifs essentiels dépendent toujours de ressources supports.
- C) La criticité dépend du contexte ; les actifs essentiels portent la valeur métier.
- D) Les actifs supports incluent aussi le personnel, les applications, les processus.
Concept : Actifs essentiels et supports — dépendances.

---

**Question 21**
Réponse : B
Explication : La PSSI doit être approuvée par une autorité disposant du pouvoir nécessaire pour engager l'organisation. Le RSSI peut rédiger le projet, mais son approbation institutionnelle est requise.
Pourquoi les autres sont incorrectes :
- A) Le problème n'est pas le caractère technique mais l'absence d'approbation.
- C) Les administrateurs sont des destinataires légitimes de la PSSI.
- D) La PSSI doit être diffusée à tous les acteurs concernés.
Concept : PSSI — processus d'élaboration et approbation.

---

**Question 22**
Réponse : C
Explication : La fonction GOVERN est une nouveauté du NIST CSF 2.0 qui rend explicite la dimension organisationnelle et décisionnelle de la cybersécurité.
Pourquoi les autres sont incorrectes :
- A) Identify existait déjà dans le CSF 1.1.
- B) Protect existait déjà.
- D) Recover existait déjà.
Concept : NIST CSF 2.0 — fonction GOVERN.

---

**Question 23**
Réponse : B
Explication : R = V × I = 2 × 3 = 6. Selon les seuils : 4 à 6 = modéré, à surveiller.
Pourquoi les autres sont incorrectes :
- A) Le score est 6, pas 5.
- C) 8-9 = élevé ; 6 n'est pas dans cette zone.
- D) 6 est modéré, pas élevé.
Concept : Calcul de criticité et seuils.

---

**Question 24**
Réponse : B
Explication : Le site chaud dispose de ressources largement opérationnelles (serveurs, données synchronisées) permettant une reprise potentiellement rapide. Le site tiède a des ressources partiellement préparées.
Pourquoi les autres sont incorrectes :
- A) C'est le site froid qui a des ressources à installer.
- C) C'est l'inverse.
- D) Ils diffèrent par le niveau de préparation et le délai de reprise.
Concept : Sites de secours — froid, tiède, chaud.

---

**Question 25**
Réponse : B
Explication : La SoD vise à empêcher qu'une même personne cumule des fonctions créant un conflit d'intérêts ou une concentration excessive des pouvoirs (ex. : approuver et exécuter un changement).
Pourquoi les autres sont incorrectes :
- A) La SoD ne réduit pas le nombre de personnes mais sépare les fonctions.
- C) Elle peut ralentir certains processus pour plus de contrôle.
- D) Elle ne simplifie pas l'organigramme.
Concept : Séparation des fonctions (SoD).

---

**Question 26**
Réponse : C
Explication : EDM (Evaluate, Direct and Monitor) est le domaine de gouvernance de COBIT 2019. Les autres domaines (APO, BAI, DSS, MEA) relèvent du management.
Pourquoi les autres sont incorrectes :
- A), B), D) Relèvent du management.
Concept : COBIT 2019 — domaines de gouvernance et management.

---

**Question 27**
Réponse : B
Explication : L'appréciation des risques selon ISO 27005 comprend : identification (décrire les risques), analyse (estimer le niveau) et évaluation (comparer aux critères d'acceptabilité).
Pourquoi les autres sont incorrectes :
- A) Mélange appréciation et traitement.
- C) Ce sont des phases du processus global, pas de l'appréciation.
- D) Ce sont des fonctions de sécurité, pas des activités d'appréciation.
Concept : ISO/IEC 27005 — appréciation des risques.

---

**Question 28**
Réponse : B
Explication : Le MTPD est la durée au-delà de laquelle les impacts d'une interruption deviennent inacceptables pour l'organisation.
Pourquoi les autres sont incorrectes :
- A) C'est le RTO.
- C) C'est le RPO.
- D) Le MTTR (Mean Time To Repair) est un concept différent.
Concept : MTPD — définition.

---

**Question 29**
Réponse : B
Explication : L'approche par vraisemblance (semi-quantitative) est privilégiée lorsqu'on manque de données historiques ou statistiques fiables pour estimer une probabilité numérique.
Pourquoi les autres sont incorrectes :
- A) C'est l'inverse : des données fiables favorisent l'approche quantitative.
- C) L'origine du risque n'est pas le critère de choix de l'approche.
- D) Le budget n'est pas le facteur déterminant.
Concept : Vraisemblance vs probabilité.

---

**Question 30**
Réponses : A et C
Explication : Le cours identifie l'authenticité, la traçabilité et la non-répudiation comme propriétés complémentaires de la triade CIA.
Pourquoi les autres sont incorrectes :
- B) Performance n'est pas une propriété de sécurité de l'information.
- D) Ergonomie n'est pas une propriété de sécurité.
Concept : Propriétés complémentaires CIA.

---

**Question 31**
Réponse : B
Explication : Un indicateur favorable (98 %) peut masquer des lacunes : comptes de secours non comptabilisés, périmètre incomplet, MFA non effectivement actif. Le recensement exhaustif est la question prioritaire.
Pourquoi les autres sont incorrectes :
- A) La modernité du MFA n'est pas la question centrale.
- C) Viser 100 % est secondaire si le périmètre n'est pas correct.
- D) Les comptes ordinaires ne sont pas le sujet de cet indicateur.
Concept : Interprétation des indicateurs de sécurité.

---

**Question 32**
Réponse : B
Explication : Le risque résiduel n'est pas nécessairement nul. Il doit être comparé aux critères d'acceptabilité et faire l'objet d'une décision formelle d'acceptation.
Pourquoi les autres sont incorrectes :
- A) Le risque résiduel n'est jamais garanti nul.
- C) Le risque résiduel doit être surveillé et réexaminé.
- D) Le risque résiduel est inférieur au risque inhérent grâce aux mesures.
Concept : Risque inhérent vs risque résiduel.

---

**Question 33**
Réponse : B
Explication : L'atelier 3 d'EBIOS RM construit les scénarios stratégiques en identifiant les chemins d'attaque via l'écosystème (prestataires, partenaires, parties prenantes).
Pourquoi les autres sont incorrectes :
- A) Les étapes techniques sont dans l'atelier 4 (scénarios opérationnels).
- C) Le calcul quantitatif n'est pas l'objet spécifique de l'atelier 3.
- D) Les mesures sont dans l'atelier 5.
Concept : EBIOS RM — atelier 3.

---

**Question 34**
Réponse : C
Explication : « Régulièrement » ne permet pas de vérifier objectivement le respect de l'exigence : aucune fréquence, aucun périmètre ni critère de contrôle n'est défini.
Pourquoi les autres sont incorrectes :
- A) L'exigence est relativement claire dans son intention.
- B) Elle ne contredit pas d'autres règles.
- D) « Données » est un périmètre vague mais l'attributabilité est secondaire ici.
Concept : PSSI — vérifiabilité des exigences.

---

**Question 35**
Réponse : B
Explication : La réplication reproduit les modifications, y compris les corruptions et les actions malveillantes. Une copie répliquée peut être corrompue si la source l'est.
Pourquoi les autres sont incorrectes :
- A) La réplication peut être plus rapide que la sauvegarde.
- C) La réplication peut concerner données et configurations.
- D) La réplication est souvent utilisée avec un site de secours chaud.
Concept : Réplication vs sauvegardes indépendantes.

---

**Question 36**
Réponse : B
Explication : L'appétence au risque représente la nature et l'ampleur des risques qu'une organisation est disposée à prendre pour atteindre ses objectifs.
Pourquoi les autres sont incorrectes :
- A) C'est le risque résiduel, pas l'appétence.
- C) Le budget sécurité en découle mais n'est pas synonyme.
- D) Le nombre de risques identifiés n'a pas de rapport.
Concept : Appétence au risque (risk appetite).

---

**Question 37**
Réponse : B
Explication : Le RSSI apporte une expertise et formule des avis, mais l'acceptation d'un risque doit relever d'une autorité habilitée, dans les limites de sa délégation.
Pourquoi les autres sont incorrectes :
- A) et C) Le RSSI n'a pas automatiquement l'autorité d'acceptation.
- D) Le DSI n'est pas non plus automatiquement l'autorité d'acceptation.
Concept : Autorité d'acceptation des risques.

---

**Question 38**
Réponse : C
Explication : ISO/IEC 27002:2022 organise ses contrôles en quatre catégories : organisationnels, humains, physiques et technologiques. « Financiers » n'en fait pas partie.
Pourquoi les autres sont incorrectes :
- A), B), D) Font partie des quatre catégories.
Concept : ISO/IEC 27002 — catégories de contrôles.

---

**Question 39**
Réponse : B
Explication : Une dépendance critique est une ressource dont l'indisponibilité empêche le fonctionnement ou la reprise d'une activité. La reprise de l'application est inutile si le serveur de base de données reste indisponible.
Pourquoi les autres sont incorrectes :
- A) L'effet cascade concerne la propagation d'une perturbation entre activités.
- C) Le risque résiduel est le niveau de risque après traitement.
- D) Le fonctionnement dégradé est un mode de maintien minimal.
Concept : BIA — dépendances critiques.

---

**Question 40**
Réponse : B
Explication : L'audit est un processus systématique, indépendant et documenté visant à obtenir des preuves objectives et à les évaluer au regard de critères définis (ISO 19011).
Pourquoi les autres sont incorrectes :
- A) L'audit ne garantit pas l'absence de vulnérabilités.
- C) L'audit doit être indépendant, pas nécessairement réalisé par le RSSI.
- D) La conformité ne démontre pas l'absence de risques résiduels.
Concept : Audit de sécurité et conformité.

---

**Question 41**
Réponse : D
Explication : R1 = 3×3 = 9, R2 = 2×4 = 8, R3 = 4×2 = 8. Ordre décroissant : R1 (9) > R2 = R3 (8). Parmi les options, D (R1 > R3 > R2) n'est pas tout à fait exacte puisque R2 = R3, mais c'est la plus proche. Toutefois, R1 > R2 > R3 (option A) est incorrecte car R2 = R3.
Réponse corrigée : B (R1 = R2 = R3) est faux car R1 ≠ R2. Réponse : A est erroné car R2 = R3. Réponse correcte : D est la meilleure approximation, car R1 est premier et les deux autres sont ex aequo.
Concept : Calcul R = V × I et hiérarchisation.

---

**Question 42**
Réponse : C
Explication : Le risque intrinsèque est évalué sans tenir compte des mesures de sécurité en place. Le risque actuel intègre l'effet des mesures existantes et reflète l'exposition réelle.
Pourquoi les autres sont incorrectes :
- A) et B) Inversent les définitions.
- D) Les deux notions sont distinctes.
Concept : MEHARI — risque intrinsèque, actuel, futur.

---

**Question 43**
Réponse : C
Explication : La consultation non autorisée de dossiers étudiants constitue une atteinte à la confidentialité (accès à des informations par une personne non autorisée).
Pourquoi les autres sont incorrectes :
- A) Le service reste disponible.
- B) Les données n'ont pas été modifiées.
- D) La non-répudiation n'est pas directement en cause ici.
Concept : Confidentialité — hameçonnage et accès non autorisé.

---

**Question 44**
Réponses : A et C
Explication : L'exercice sur table simule un scénario pour tester les procédures et la coordination. Le test de basculement vérifie réellement la capacité technique de reprise.
Pourquoi les autres sont incorrectes :
- B) Lire un rapport annuel n'est pas un test de continuité.
- D) Revoir les contrats est une activité de gestion, pas un test.
Concept : Tests de continuité — modalités.

---

**Question 45**
Réponse : B
Explication : ISO 27014 = gouvernance ; ISO 27001 = exigences SMSI ; ISO 27002 = recommandations de contrôles. Ce sont des référentiels complémentaires, pas interchangeables.
Pourquoi les autres sont incorrectes :
- A) Inverse les rôles des trois normes.
- C) Elles ne sont pas interchangeables.
- D) C'est ISO 27001 qui est la base de la certification, pas ISO 27002.
Concept : Articulation des référentiels ISO.

---

**Question 46**
Réponses : A et C
Explication : Des investissements sans orientations approuvées montrent une absence d'orientation (défaillance de gouvernance). L'absence de présentation des résultats à la direction montre une insuffisance de surveillance.
Pourquoi les autres sont incorrectes :
- B) Le RSSI propose des améliorations = fonctionnement normal.
- D) Un audit révélant des non-conformités = fonctionnement normal de l'audit.
Concept : Défaillances de la gouvernance.

---

**Question 47**
Réponse : B
Explication : Le RPO (Recovery Point Objective) exprime la perte temporelle maximale de données que l'organisation prévoit de tolérer.
Pourquoi les autres sont incorrectes :
- A) C'est le RTO qui concerne le délai de reprise.
- C) Le RPO concerne les données, pas le délai de reprise du service.
- D) RPO et RTO sont des concepts distincts.
Concept : RPO — définition et distinction avec RTO.

---

**Question 48**
Réponse : B
Explication : Un sinistre provoque des dommages ou une interruption importante. Une crise exige une coordination exceptionnelle et des décisions au-delà des procédures habituelles.
Pourquoi les autres sont incorrectes :
- A) Un incident peut rester mineur.
- C) L'activation du PCA dépend de la gravité, pas uniquement du terme « crise ».
- D) Un sinistre est plus grave qu'un simple incident.
Concept : Incident, sinistre, crise — distinctions.

---

**Question 49**
Réponse : B
Explication : Après l'évaluation du risque, on examine les critères d'acceptation et les options de traitement disponibles avant de prendre une décision.
Pourquoi les autres sont incorrectes :
- A) La mise en œuvre vient après la décision de traitement.
- C) La communication aux utilisateurs n'est pas l'étape suivante immédiate.
- D) On ne supprime pas un risque du registre sans décision formelle.
Concept : Circuit de décision relatif aux risques.

---

**Question 50**
Réponse : C
Explication : Une panne de serveur empêche l'accès aux dossiers, compromettant la disponibilité. Les données ne sont pas nécessairement altérées (intégrité préservée) ni divulguées (confidentialité préservée).
Pourquoi les autres sont incorrectes :
- A) et B) Non directement affectées par une panne.
- D) L'authenticité n'est pas concernée.
Concept : Disponibilité — panne de serveur.

---

**Question 51**
Réponse : C
Explication : Respond = agir face aux incidents de cybersécurité détectés (analyse, confinement, éradication, communication).
Pourquoi les autres sont incorrectes :
- A) C'est Govern.
- B) C'est Identify.
- D) C'est Recover.
Concept : NIST CSF 2.0 — fonctions.

---

**Question 52**
Réponse : C
Explication : La cyberassurance permet de transférer (partager) une partie des conséquences financières du risque à un tiers (l'assureur).
Pourquoi les autres sont incorrectes :
- A) La réduction implique des mesures techniques/organisationnelles diminuant le risque.
- B) L'évitement supprime l'activité à risque.
- D) L'acceptation conserve le risque sans action particulière.
Concept : Transfert/partage du risque.

---

**Question 53**
Réponse : B
Explication : L'atelier 4 d'EBIOS RM décrit les étapes techniques et opérationnelles d'un chemin d'attaque (modes opératoires de l'attaquant).
Pourquoi les autres sont incorrectes :
- A) C'est l'atelier 1.
- C) C'est l'atelier 2.
- D) C'est l'atelier 5.
Concept : EBIOS RM — atelier 4 (scénarios opérationnels).

---

**Question 54**
Réponse : B
Explication : Le fonctionnement dégradé maintient un service minimal acceptable sans toutes les capacités habituelles, en préservant les exigences essentielles de sécurité et d'intégrité.
Pourquoi les autres sont incorrectes :
- A) Le fonctionnement dégradé ne signifie pas l'arrêt total.
- C) Le basculement vers un site chaud est une stratégie différente.
- D) La perte de données n'est pas acceptée par le mode dégradé.
Concept : Fonctionnement dégradé.

---

**Question 55**
Réponse : B
Explication : La DG est Accountable pour l'approbation des orientations de sécurité : elle détient l'autorité finale et répond du résultat.
Pourquoi les autres sont incorrectes :
- A) Le RSSI ou la DSI sont souvent R (réalisent la préparation).
- C) et D) La DG est l'autorité décisionnelle, pas un simple consulté ou informé pour cette activité.
Concept : Matrice RACI — exemple universitaire.

---

**Question 56**
Réponse : B
Explication : La découverte d'une vulnérabilité critique modifie le contexte de risque et justifie une réévaluation selon ISO 27005.
Pourquoi les autres sont incorrectes :
- A) Un changement de directeur commercial n'affecte pas directement le contexte de risque IT.
- C) et D) Ne modifient pas significativement le contexte de risque de sécurité.
Concept : ISO 27005 — surveillance et réexamen.

---

**Question 57**
Réponse : B
Explication : La proportionnalité signifie que les exigences de sécurité doivent tenir compte du contexte, de la taille et des objectifs de l'organisation.
Pourquoi les autres sont incorrectes :
- A) Les mesures doivent être adaptées, pas uniformes.
- C) et D) La proportionnalité ne se réduit pas à un ratio financier ou numérique.
Concept : Principes de gouvernance — proportionnalité.

---

**Question 58**
Réponse : B
Explication : Selon les seuils du cours : 1-3 = faible, 4-6 = modéré, 8-9 = élevé, 12-16 = critique. R = 6 est modéré.
Pourquoi les autres sont incorrectes :
- A) Faible = 1-3.
- C) Élevé = 8-9.
- D) Critique = 12-16.
Concept : Seuils de criticité.

---

**Question 59**
Réponse : B
Explication : La règle 3-2-1 : 3 copies des données (dont l'original), 2 types de supports ou technologies différents, 1 copie hors site.
Pourquoi les autres sont incorrectes :
- A), C), D) Ne correspondent pas à la règle 3-2-1.
Concept : Stratégie de sauvegarde 3-2-1.

---

**Question 60**
Réponse : B
Explication : Le reporting à la direction doit faciliter les décisions : risques significatifs, arbitrages nécessaires, points en attente. Les détails techniques relèvent des équipes opérationnelles.
Pourquoi les autres sont incorrectes :
- A), C), D) Sont des informations opérationnelles inadaptées au niveau direction.
Concept : Reporting et adaptation aux décideurs.

---

**Question 61**
Réponse : B
Explication : Le diagnostic des services de sécurité dans MEHARI évalue la qualité des mesures existantes et leur contribution à la réduction du risque intrinsèque vers le risque actuel.
Pourquoi les autres sont incorrectes :
- A) MEHARI n'est pas une méthode quantitative de probabilité.
- C) Les valeurs métier sont identifiées en amont.
- D) La matrice RACI relève de la gouvernance.
Concept : MEHARI — diagnostic des services de sécurité.

---

**Question 62**
Réponse : B
Explication : La traçabilité est la capacité à reconstituer les actions et événements sur un système, permettant de savoir qui a fait quoi et quand.
Pourquoi les autres sont incorrectes :
- A) Retrouver un document supprimé relève de la restauration.
- C) Le chiffrement assure la confidentialité.
- D) La détection en temps réel est une fonction de sécurité, pas la traçabilité elle-même.
Concept : Propriétés complémentaires — traçabilité.

---

**Question 63**
Réponse : B
Explication : Définir les RTO uniquement à partir des capacités techniques existantes (sans considérer les besoins métier) est une erreur fréquente. Les RTO doivent découler des exigences métier, puis être confrontés aux capacités.
Pourquoi les autres sont incorrectes :
- A), C), D) Sont de bonnes pratiques, pas des erreurs.
Concept : BIA — erreurs fréquentes.

---

**Question 64**
Réponse : B
Explication : L'escalade soumet la décision à un niveau d'autorité supérieur lorsque les limites de délégation sont dépassées, et doit conduire à une décision identifiable.
Pourquoi les autres sont incorrectes :
- A) Ignorer n'est pas escalader.
- C) L'escalade ne réduit pas automatiquement le risque.
- D) Communiquer aux utilisateurs n'est pas une escalade décisionnelle.
Concept : Mécanismes d'escalade des risques.

---

**Question 65**
Réponse : C
Explication : ISO/IEC 27001 est une norme d'exigences permettant la certification d'un SMSI par un organisme accrédité.
Pourquoi les autres sont incorrectes :
- A) ISO 27002 = recommandations de contrôles.
- B) ISO 27005 = recommandations de gestion des risques.
- D) NIST CSF 2.0 = cadre de référence, non certifiable.
Concept : Certification SMSI — ISO/IEC 27001.

---

**Question 66**
Réponse : D
Explication : La création (introduction) d'un faux document dans le système = fabrication. La modification altère un document existant.
Pourquoi les autres sont incorrectes :
- A) Interception = accès non autorisé à une information.
- B) Interruption = blocage du service.
- C) Modification = altération d'un document existant, pas création d'un faux.
Concept : Classification des attaques — fabrication.

---

**Question 67**
Réponse : B
Explication : La réplication synchrone confirme l'écriture sur toutes les copies requises avant de valider la transaction, réduisant fortement le risque de perte de données.
Pourquoi les autres sont incorrectes :
- A) La réplication synchrone est généralement plus coûteuse.
- C) C'est l'inverse : la réplication asynchrone présente un risque de divergence.
- D) Elle est utilisée en fonctionnement normal.
Concept : Réplication synchrone vs asynchrone.

---

**Question 68**
Réponse : B
Explication : Le rattachement du RSSI varie selon l'organisation. Le cours précise que le RSSI n'est pas nécessairement subordonné à la DSI.
Pourquoi les autres sont incorrectes :
- A) ISO 27001 n'impose aucune structure organisationnelle précise.
- C) La DSI gère l'IT, mais le RSSI peut relever de la DG.
- D) Le RSSI ne remplace pas le DSI ; leurs missions sont complémentaires.
Concept : Organisation — rattachement du RSSI.

---

**Question 69**
Réponse : B
Explication : Une exception doit être formellement documentée : exigence concernée, justification, autorité d'approbation, durée de validité, mesures compensatoires éventuelles.
Pourquoi les autres sont incorrectes :
- A) Une exception verbale n'est pas traçable.
- C) Les exceptions sont possibles mais encadrées.
- D) Les exceptions sont accordées par une autorité, pas automatiquement.
Concept : PSSI — gestion des exceptions.

---

**Question 70**
Réponses : A et C
Explication : Le cours identifie six dimensions d'impact : financière, opérationnelle, juridique, réputationnelle, humaine et informationnelle.
Pourquoi les autres sont incorrectes :
- B) « Esthétique » n'est pas une dimension d'impact reconnue.
- D) « Météorologique » est une cause possible, pas une dimension d'impact.
Concept : BIA — dimensions des impacts.

---

**Question 71**
Réponse : B
Explication : L'alignement stratégique signifie que les décisions de sécurité doivent contribuer à la réalisation des objectifs de l'organisation, et non constituer une activité isolée.
Pourquoi les autres sont incorrectes :
- A) L'inverse de l'alignement.
- C) et D) Ne correspondent pas au principe d'alignement stratégique.
Concept : Principes de gouvernance — alignement stratégique.

---

**Question 72**
Réponse : B
Explication : Bien que R1 = R2 = 8, R1 a un impact critique (I=4) qui peut influencer les décisions de traitement. Le score seul ne suffit pas ; la nature de l'impact doit aussi être considérée.
Pourquoi les autres sont incorrectes :
- A) Les deux risques peuvent nécessiter des traitements différents malgré le même score.
- C) La vraisemblance plus élevée ne signifie pas automatiquement priorité.
- D) Le score est un indicateur, pas le seul critère de décision.
Concept : Interprétation des scores de risque — limites.

---

**Question 73**
Réponse : B
Explication : APO13 (Managed Security) dans COBIT 2019 traite spécifiquement de la gestion de la sécurité de l'information.
Pourquoi les autres sont incorrectes :
- A) EDM03 = optimisation des risques au niveau gouvernance.
- C) BAI01 = gestion des programmes.
- D) DSS01 = gestion des opérations.
Concept : COBIT 2019 — objectifs de sécurité.

---

**Question 74**
Réponse : C
Explication : La consultation non autorisée d'un dossier personnel = violation de la confidentialité (accès par une personne non autorisée).
Pourquoi les autres sont incorrectes :
- A) Aucune modification.
- B) Le service reste accessible.
- D) L'authenticité n'est pas en cause.
Concept : Confidentialité — violation.

---

**Question 75**
Réponse : B
Explication : Le split-brain survient lors d'un basculement non maîtrisé : deux instances se considèrent simultanément comme principale, créant des incohérences de données.
Pourquoi les autres sont incorrectes :
- A) Le fonctionnement dégradé n'implique pas de split-brain.
- C) Le retour au nominal est l'inverse du basculement.
- D) Les tests de restauration ne créent pas de split-brain.
Concept : Basculement — risque de split-brain.

---

**Question 76**
Réponse : B
Explication : ISO 22301 est la référence pour le système de management de la continuité d'activité (SMCA).
Pourquoi les autres sont incorrectes :
- A) ISO 27001 = SMSI, pas SMCA.
- C) ISO 27005 = gestion des risques.
- D) NIST CSF = cybersécurité, pas continuité d'activité.
Concept : Normes PCA/PRA — ISO 22301.

---

**Question 77**
Réponses : A et C
Explication : Une modification importante du SI ou une nouvelle obligation légale modifient le contexte et justifient une révision de la PSSI.
Pourquoi les autres sont incorrectes :
- B) Le changement de prestataire de nettoyage n'affecte pas la PSSI.
- D) Un article de presse ne justifie pas une révision formelle.
Concept : PSSI — déclencheurs de révision.

---

**Question 78**
Réponse : C
Explication : Les trois origines sont : techniques, humaines et naturelles. « Financières » n'est pas une origine d'éléments perturbateurs dans la classification du cours.
Pourquoi les autres sont incorrectes :
- A), B), D) Font partie des trois catégories du cours.
Concept : Origines des éléments perturbateurs.

---

**Question 79**
Réponse : C
Explication : Check = vérifier, évaluer les résultats, mesurer les performances et la conformité par rapport aux objectifs planifiés.
Pourquoi les autres sont incorrectes :
- A) C'est Plan.
- B) C'est Do.
- D) C'est Act.
Concept : Cycle PDCA — phase Check.

---

**Question 80**
Réponse : C
Explication : L'évitement consiste à supprimer l'activité ou la situation à l'origine du risque (ex. : abandonner un service exposé dont le risque est inacceptable).
Pourquoi les autres sont incorrectes :
- A) L'antivirus = réduction du risque.
- B) L'assurance = transfert du risque.
- D) Accepter = conserver le risque.
Concept : Options de traitement — évitement.

---

**Question 81**
Réponse : B
Explication : La redevabilité (accountability) est l'obligation de rendre compte des décisions et des résultats devant une instance compétente.
Pourquoi les autres sont incorrectes :
- A) C'est la responsabilité (responsibility).
- C) C'est la consultation.
- D) C'est la délégation.
Concept : Autorité, responsabilité, redevabilité, délégation.

---

**Question 82**
Réponse : B
Explication : Le RTO fixé (1 h) n'est pas atteint par la capacité démontrée (3 h). Cet écart nécessite soit une amélioration technique, soit une révision du RTO, en lien avec le MTPD.
Pourquoi les autres sont incorrectes :
- A) Le RTO n'est pas respecté (3 h > 1 h).
- C) Augmenter le MTPD n'est pas une décision technique mais métier.
- D) 3 h < MTPD ne suffit pas si le RTO n'est pas atteint.
Concept : Écart entre RTO et capacité démontrée.

---

**Question 83**
Réponse : B
Explication : Le socle de sécurité d'EBIOS RM représente les mesures de base dont l'absence constitue un écart par rapport aux bonnes pratiques et aux exigences fondamentales.
Pourquoi les autres sont incorrectes :
- A) Le socle n'est pas un budget.
- C) Les actifs essentiels sont identifiés dans l'atelier 1, mais constituent un élément distinct du socle.
- D) Le plan de traitement est dans l'atelier 5.
Concept : EBIOS RM — atelier 1, socle de sécurité.

---

**Question 84**
Réponse : B
Explication : La conformité ne démontre pas à elle seule l'absence de vulnérabilités ou de risques résiduels. Un contrôle peut être conforme sans être suffisamment efficace.
Pourquoi les autres sont incorrectes :
- A), C), D) Surestiment la portée de la conformité.
Concept : Conformité vs efficacité — distinction.

---

**Question 85**
Réponse : B
Explication : L'organisation de la sécurité repose sur trois niveaux : stratégique (orientations), tactique (politiques et programmes) et opérationnel (application et traitement).
Pourquoi les autres sont incorrectes :
- A), C), D) Ne correspondent pas à la structuration organisationnelle décrite dans le cours.
Concept : Organisation de la sécurité — trois niveaux.

---

**Question 86**
Réponse : C
Explication : La palliation vise à limiter les conséquences d'un incident et à permettre la reprise d'activité (ex. : restauration à partir de sauvegardes).
Pourquoi les autres sont incorrectes :
- A) C'est la prévention.
- B) C'est la dissuasion.
- D) C'est le confinement.
Concept : MEHARI — palliation.

---

**Question 87**
Réponses : A et C
Explication : Les orientations stratégiques et le cadre de responsabilités sont des instruments de gouvernance (orienter et définir les autorités).
Pourquoi les autres sont incorrectes :
- B) Les scripts de configuration sont opérationnels.
- D) Les procédures de sauvegarde sont opérationnelles.
Concept : Instruments de gouvernance.

---

**Question 88**
Réponse : B
Explication : Selon ISO 27005, pour chaque risque, on documente le scénario, les actifs concernés, les hypothèses et critères utilisés, le niveau estimé et la décision d'évaluation.
Pourquoi les autres sont incorrectes :
- A), C), D) Sont insuffisants individuellement.
Concept : ISO 27005 — documentation des risques.

---

**Question 89**
Réponse : B
Explication : En architecture actif-actif, les instances participent simultanément au service. En cas de défaillance d'une instance, les autres continuent par répartition ou retrait.
Pourquoi les autres sont incorrectes :
- A) Le service n'est pas interrompu si les autres instances fonctionnent.
- C) Le basculement est automatique ou transparent dans une architecture actif-actif.
- D) Les données ne sont pas automatiquement perdues.
Concept : Architectures actif-actif vs actif-passif.

---

**Question 90**
Réponse : B
Explication : La formule T_MFA = (N_comptes couverts / N_comptes concernés) × 100 calcule le taux de déploiement du MFA sur le périmètre concerné.
Pourquoi les autres sont incorrectes :
- A) Ce n'est pas un taux de disponibilité.
- C) et D) Ne correspondent pas à la formule.
Concept : Construction d'un indicateur — formule T_MFA.

---

**Question 91**
Réponse : B
Explication : R1 = 9, R2 = 8, R3 = 8. Selon les seuils : 8-9 = élevé, traitement prioritaire. Les trois risques nécessitent un traitement prioritaire.
Pourquoi les autres sont incorrectes :
- A) R2 et R3 sont aussi dans la zone élevée.
- C) R3 est au même niveau que R2.
- D) Tous sont en zone élevée, pas acceptables.
Concept : Seuils de criticité et priorisation.

---

**Question 92**
Réponse : B
Explication : Le processus d'élaboration de la PSSI : cadrer → rédiger → consulter → approuver → diffuser. Après la rédaction, la consultation des acteurs concernés permet d'ajuster le document.
Pourquoi les autres sont incorrectes :
- A) La diffusion vient après l'approbation.
- C) L'approbation vient après la consultation.
- D) La révision est un processus ultérieur.
Concept : PSSI — processus d'élaboration.

---

**Question 93**
Réponse : B
Explication : La revue de direction examine la pertinence, l'adéquation et l'efficacité du SMSI, et produit des décisions d'amélioration.
Pourquoi les autres sont incorrectes :
- A) Les procédures opérationnelles sont du ressort du management.
- C) Les tests de restauration sont opérationnels.
- D) La formation est une activité opérationnelle.
Concept : Revue de direction du SMSI.

---

**Question 94**
Réponse : B
Explication : L'arbitrage doit prendre en compte le risque résiduel, le coût, l'impact sur les usages et les obligations légales. Un coût faible ne justifie pas de conserver un risque élevé.
Pourquoi les autres sont incorrectes :
- A) Un coût faible n'est pas une justification suffisante.
- C) L'arbitrage est une décision de direction, pas uniquement du RSSI.
- D) L'option la plus coûteuse n'est pas nécessairement la plus adaptée.
Concept : Arbitrage sécurité, coûts et objectifs métier.

---

**Question 95**
Réponse : C
Explication : GV.RM (Risk Management Strategy) appartient à la fonction GOVERN du NIST CSF 2.0.
Pourquoi les autres sont incorrectes :
- A) Identify a ses propres catégories (ID.AM, ID.RA, etc.).
- B) Protect concerne les protections (PR.*).
- D) Detect concerne la détection (DE.*).
Concept : NIST CSF 2.0 — catégories de GOVERN.

---

**Question 96**
Réponse : B
Explication : Face à une non-conformité : corriger la situation, rechercher la cause racine et définir une action corrective pour empêcher sa récurrence.
Pourquoi les autres sont incorrectes :
- A) Ignorer une non-conformité est inadmissible.
- C) Blâmer n'est pas une démarche corrective.
- D) Supprimer l'exigence ne résout pas le problème sous-jacent.
Concept : Traitement des non-conformités.

---

**Question 97**
Réponse : B
Explication : La documentation d'acceptation doit préciser le risque, les options examinées, les motifs, l'autorité ayant approuvé, les conditions et modalités de réexamen.
Pourquoi les autres sont incorrectes :
- A) La signature seule est insuffisante.
- C) et D) Sont des éléments partiels.
Concept : Documentation d'une décision d'acceptation.

---

**Question 98**
Réponse : B
Explication : Le MTPD est une limite d'acceptabilité métier (durée maximale tolérable), tandis que le RTO est un objectif de reprise technique (délai cible). Ils couvrent des dimensions différentes.
Pourquoi les autres sont incorrectes :
- A) Ils ne sont pas synonymes.
- C) Le RTO doit être inférieur au MTPD.
- D) Le MTPD concerne les activités, pas les données.
Concept : MTPD vs RTO — distinction.

---

**Question 99**
Réponse : B
Explication : Le pilotage de la sécurité se décline en trois dimensions : mise en œuvre (les mesures sont-elles déployées ?), conformité (les exigences sont-elles respectées ?) et efficacité (les résultats attendus sont-ils atteints ?).
Pourquoi les autres sont incorrectes :
- A) Prévention/détection/réponse sont des fonctions de sécurité opérationnelle.
- C) Stratégique/tactique/opérationnel sont des niveaux organisationnels.
- D) Identification/évaluation/traitement sont les phases de gestion des risques.
Concept : Pilotage de la sécurité — trois dimensions.

---

**Question 100**
Réponses : A et C
Explication : A) La gouvernance fixe les orientations et surveille ; le management organise la mise en œuvre (correct). C) Le PCA maintient les activités prioritaires ; le PRA rétablit les services IT (correct).
Pourquoi les autres sont incorrectes :
- B) Un score élevé ne déclenche pas automatiquement un traitement ; une décision humaine est nécessaire.
- D) La certification ISO 27001 ne garantit pas l'absence totale de risques.
Concept : Synthèse — gouvernance/management et PCA/PRA.

---
