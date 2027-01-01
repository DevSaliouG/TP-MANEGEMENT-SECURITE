# Corrigé expliqué — QCM PCA / PRA

---

### Question 1 — Réponse : **B**
**Maintenir les activités prioritaires à un niveau de service acceptable pendant et après une perturbation.**

- A est incorrect : c'est le rôle du PRA, pas du PCA.
- C est incorrect : le PCA ne vise pas à empêcher toute interruption, mais à maintenir les activités prioritaires malgré une perturbation.
- D est incorrect : c'est le rôle de l'analyse et de l'évaluation des risques.

*Concept : définition du PCA.*

---

### Question 2 — Réponse : **C**
**Rétablir les services informatiques conformément aux objectifs de reprise définis.**

- A est incorrect : la prévention des cyberattaques relève de la sécurité opérationnelle, pas du PRA.
- B est incorrect : la documentation des responsabilités relève de la gouvernance.
- D est incorrect : le PRA ne garantit pas la disponibilité permanente ; il organise la restauration.

*Concept : définition du PRA informatique.*

---

### Question 3 — Réponse : **B**
**Le PCA est métier et organisationnel, le PRA est principalement technique.**

- A est l'inverse de la réalité.
- C et D sont des affirmations inexactes.

*Concept : distinction PCA/PRA.*

---

### Question 4 — Réponse : **B**
**La durée au-delà de laquelle les impacts d'une interruption deviennent inacceptables pour l'organisation.**

- A décrit le RTO.
- C décrit le RPO.
- D ne correspond à aucune définition normative.

*Concept : définition du MTPD.*

---

### Question 5 — Réponse : **C**
**RTO < MTPD.**

Le RTO doit permettre la reprise avant que les impacts ne deviennent inacceptables (MTPD). La marge permet de gérer des imprévus. Si RTO ≥ MTPD, la reprise risque de survenir trop tard.

*Concept : relation RTO/MTPD.*

---

### Question 6 — Réponse : **B**
**Le point dans le temps jusqu'auquel les données doivent être restaurées.**

- A décrit un aspect du RTO.
- C décrit le MTPD.
- D ne correspond pas au RPO.

*Concept : définition du RPO.*

---

### Question 7 — Réponses : **A, C**
**Identification des activités prioritaires et détermination des délais critiques.**

- B est un résultat d'audit de vulnérabilités, pas de la BIA.
- D relève de l'évaluation des risques (vraisemblance), pas de la BIA qui se concentre sur les conséquences d'une interruption sans nécessiter l'estimation de probabilités.

*Concept : résultats de la BIA.*

---

### Question 8 — Réponse : **B**
**La BIA analyse les conséquences d'une interruption sans nécessairement estimer sa probabilité.**

- A est faux : la BIA est davantage orientée métier que technique.
- C est un jugement de valeur incorrect.
- D est faux : la BIA complète l'évaluation des risques mais ne la remplace pas.

*Concept : distinction BIA / évaluation des risques.*

---

### Question 9 — Réponse : **B**
**La marge de 4 heures entre le RTO et le MTPD permet de gérer des difficultés imprévues lors de la reprise.**

- A est incorrect : le RTO est un objectif cible, pas une garantie exacte.
- C est incorrect : le MTPD est une limite, pas une prédiction de durée d'interruption.
- D est incorrect : le RTO doit toujours être inférieur au MTPD.

*Concept : relation RTO < MTPD et marge de sécurité.*

---

### Question 10 — Réponse : **C**
**Sauvegarde différentielle.**

- B (incrémentale) copie les modifications depuis la dernière sauvegarde pertinente (complète ou incrémentale).
- C (différentielle) copie les modifications depuis la dernière sauvegarde complète uniquement.

*Concept : types de sauvegarde.*

---

### Question 11 — Réponse : **B**
**3 copies des données, 2 types de supports, 1 copie hors site.**

Les autres propositions ne correspondent pas à la règle 3-2-1.

*Concept : règle 3-2-1 de sauvegarde.*

---

### Question 12 — Réponses : **A, C**
**Confirmation après validation sur toutes les copies requises ; peut réduire fortement la perte des écritures confirmées.**

- B décrit la réplication asynchrone.
- D est faux : la réplication synchrone est généralement plus coûteuse en raison de la latence et de la coordination nécessaires.

*Concept : réplication synchrone.*

---

### Question 13 — Réponse : **B**
**Elle peut propager des suppressions, corruptions ou modifications malveillantes.**

C'est pourquoi la réplication ne remplace pas les sauvegardes indépendantes. Les autres propositions sont factuellement incorrectes.

*Concept : limites de la réplication.*

---

### Question 14 — Réponse : **C**
**Des ressources partiellement préparées nécessitant une activation.**

- A décrit un site chaud.
- B décrit un site froid.
- D décrit une architecture actif-actif, pas un site tiède.

*Concept : sites de secours (froid/tiède/chaud).*

---

### Question 15 — Réponse : **B**
**Le failover bascule vers le secours, le failback revient vers le principal.**

- A est incorrect : les deux peuvent être automatiques ou manuels selon la conception.
- C et D sont des affirmations inexactes.

*Concept : failover et failback.*

---

### Question 16 — Réponse : **B**
**L'instance de secours est activée ou promue pour prendre le relais.**

C'est le principe de l'architecture actif-passif : une instance attend et est activée en cas de défaillance de la principale.

*Concept : architecture actif-passif.*

---

### Question 17 — Réponse : **C**
**Attaque par rançongiciel.**

- A est physique, B est humaine, D est externe/technique.

*Concept : catégories d'événements perturbateurs.*

---

### Question 18 — Réponse : **B**
**La crise exige une coordination et des décisions exceptionnelles, l'incident est une perturbation ponctuelle.**

Un incident ne devient pas nécessairement une crise. L'escalade dépend de la gravité et des critères définis.

*Concept : incident vs sinistre vs crise.*

---

### Question 19 — Réponses : **A, C**
**Confondre le MTPD avec le RTO ; définir les RTO à partir des capacités techniques.**

- B n'est pas une erreur : les échelles qualitatives sont acceptées dans une BIA.
- D n'est pas une erreur : l'implication des responsables métier est au contraire une bonne pratique.

*Concept : erreurs fréquentes dans une BIA.*

---

### Question 20 — Réponse : **C**
**Le système de management de la continuité d'activité (SMCA).**

- A correspond à ISO/IEC 27005.
- B correspond à ISO/IEC 27001.
- D correspond à ISO/IEC 27002.

*Concept : normes de référence.*

---

### Question 21 — Réponse : **B**
**Améliorer la stratégie de reprise ou réexaminer les objectifs et les risques résiduels.**

- A est incorrect : un écart significatif ne doit pas être ignoré.
- C est incorrect : le MTPD est une limite métier qui ne doit pas être modifiée pour compenser une insuffisance technique.
- D est incorrect et disproportionné.

*Concept : confrontation objectifs métier / capacités techniques.*

---

### Question 22 — Réponse : **B**
**Maintenir certaines fonctions à un niveau minimal acceptable.**

Le fonctionnement dégradé n'implique ni l'arrêt complet, ni le basculement automatique, ni une restauration complète.

*Concept : fonctionnement dégradé.*

---

### Question 23 — Réponses : **A, C**
**Financière et réputationnelle.**

Les six dimensions d'impact du cours sont : financière, opérationnelle, juridique, réputationnelle, humaine, informationnelle. « Algorithmique » et « syntaxique » n'en font pas partie.

*Concept : dimensions des impacts d'une interruption.*

---

### Question 24 — Réponse : **B**
**Deux approches complémentaires.**

La gestion des risques cherche à réduire l'exposition aux perturbations. Le PCA/PRA prépare la prise en charge des perturbations qui surviennent malgré les mesures de prévention.

*Concept : relation gestion des risques / continuité d'activité.*

---

### Question 25 — Réponse : **B**
**Les données des 15 dernières minutes avant l'incident pourraient être perdues.**

- A confond RPO et RTO.
- C confond RPO et fréquence de sauvegarde (le RPO est un objectif, pas une fréquence).
- D confond RPO et temps de basculement.

*Concept : définition du RPO.*

---

### Question 26 — Réponse : **C**
**S3 — Site chaud avec réplication asynchrone (110 000 $).**

S1 ne respecte ni le RTO (8 h > 1 h) ni le RPO (24 h > 5 min). S2 ne respecte pas le RTO (2 h > 1 h). S4 dépasse le budget (160 000 $ > 120 000 $). Seule S3 respecte les trois contraintes simultanément.

*Concept : sélection multicritère (étude de cas FinanciaPay).*

---

### Question 27 — Réponse : **B**
**Les modifications non encore répliquées au moment de l'incident peuvent être perdues.**

La réplication asynchrone comporte un décalage. Les écritures effectuées entre la dernière réplication et l'incident ne sont pas nécessairement disponibles sur le secours.

*Concept : limite de la réplication asynchrone.*

---

### Question 28 — Réponse : **C**
**Exercice sur table.**

Le test de restauration et le test de basculement impliquent une exécution réelle. La simulation de perturbation majeure est un exercice complet impliquant les équipes. L'exercice sur table est une discussion théorique.

*Concept : modalités de test de continuité.*

---

### Question 29 — Réponse : **B**
**La création de deux instances principales concurrentes non coordonnées.**

Un split-brain est un risque critique du basculement : deux systèmes pensent chacun être le principal et acceptent des écritures indépendantes.

*Concept : risques du basculement.*

---

### Question 30 — Réponses : **A, C**
**Cause de l'incident maîtrisée ; données réconciliées et cohérentes.**

B et D sont des propositions absurdes sans rapport avec le failback.

*Concept : conditions du retour au nominal.*

---

### Question 31 — Réponse : **A**
**L'incrémentale copie depuis la dernière sauvegarde pertinente ; la différentielle copie depuis la dernière complète.**

- B est incorrect : l'incrémentale est généralement moins volumineuse.
- C est faux.
- D est faux : l'incrémentale permet la restauration.

*Concept : sauvegarde incrémentale vs différentielle.*

---

### Question 32 — Réponse : **C**
**Valider les résultats.**

L'étape de validation consiste à arbitrer et obtenir l'approbation par les responsables concernés, en confrontant les exigences identifiées aux réalités de l'organisation.

*Concept : étapes de la BIA.*

---

### Question 33 — Réponse : **C**
**Un prestataire de maintenance disposant d'un accès distant.**

- A est une dépendance technologique.
- B est une dépendance humaine.
- D est une dépendance organisationnelle.

*Concept : catégories de dépendances critiques.*

---

### Question 34 — Réponse : **B**
**L'exécution régulière de tests et d'exercices.**

Sans tests, on ne peut pas démontrer que le plan permettra effectivement d'atteindre les objectifs de reprise.

*Concept : nécessité des tests de continuité.*

---

### Question 35 — Réponse : **B**
**Identifier les ressources qui doivent être disponibles pour assurer le fonctionnement ou la reprise d'une activité.**

La reprise d'une application ne suffit pas si une ressource indispensable à son exploitation reste indisponible.

*Concept : analyse des dépendances dans la BIA.*

---

### Question 36 — Réponse : **B**
**Non, la continuité vise un niveau de service acceptable pour les activités prioritaires, pas nécessairement le niveau nominal.**

C'est un piège d'examen fréquent : continuité d'activité ≠ disponibilité permanente de tous les services.

*Concept : définition de la continuité d'activité.*

---

### Question 37 — Réponses : **A, C**
**Préserver les exigences essentielles de sécurité ; limitation temporaire des fonctions non essentielles.**

- B est incorrect : le mode dégradé ne justifie pas l'abandon des mesures de sécurité.
- D est faux : le fonctionnement dégradé est une stratégie reconnue et admise.

*Concept : fonctionnement dégradé.*

---

### Question 38 — Réponse : **B**
**Un écart entre l'objectif de reprise et la capacité effective, nécessitant des actions correctives.**

- A est incorrect : un test révélant un écart est un résultat utile, pas un test invalide.
- C est incorrect : le RTO est un objectif métier, il ne doit pas être automatiquement aligné sur la capacité mesurée.
- D n'a pas de sens : le MTPD est une limite métier indépendante.

*Concept : évaluation de l'efficacité d'une stratégie de reprise.*
