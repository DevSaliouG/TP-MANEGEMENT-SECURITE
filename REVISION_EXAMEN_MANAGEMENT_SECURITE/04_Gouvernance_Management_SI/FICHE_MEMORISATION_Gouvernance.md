# Fiche de mémorisation rapide — Gouvernance et management de la sécurité des SI

---

## Définitions incontournables

| Terme | Définition |
|-------|-----------|
| **Gouvernance de la sécurité** | Système par lequel une organisation oriente et surveille ses activités de sécurité |
| **Management de la sécurité** | Organisation et conduite des activités destinées à protéger l'information |
| **PSSI** | Politique de Sécurité des Systèmes d'Information : document de référence formalisant les orientations et exigences générales de sécurité |
| **SMSI** | Système de Management de la Sécurité de l'Information (ISO 27001) |
| **Appétence au risque** | Nature et ampleur des risques qu'une organisation est disposée à prendre |
| **Tolérance au risque** | Variation ou exposition acceptée dans un contexte déterminé |
| **Non-conformité** | Non-satisfaction d'une exigence applicable |
| **Indicateur** | Mesure structurée permettant de suivre un aspect du dispositif de sécurité |
| **SoD** | Segregation of Duties — séparation des fonctions |

---

## Gouvernance vs Management — Résumé express

| | Gouvernance | Management |
|-|-------------|------------|
| **Quoi ?** | Orienter, surveiller | Planifier, exécuter |
| **Question** | Quels résultats ? | Comment les atteindre ? |
| **Qui ?** | Instances dirigeantes | Direction exécutive |

---

## Matrice RACI

| Lettre | Signification | En bref |
|--------|---------------|---------|
| **R** | Responsible | Fait le travail |
| **A** | Accountable | Répond du résultat, approuve |
| **C** | Consulted | Donne son avis avant |
| **I** | Informed | Est informé après |

> Règle : **un seul A par activité**, plusieurs R possibles.

---

## Acteurs clés et rôles

| Acteur | Rôle principal |
|--------|---------------|
| **Direction générale** | Oriente, arbitre, alloue les ressources, surveille |
| **RSSI** | Coordonne la sécurité, conseille, suit les risques |
| **DSI** | Pilote les services IT, déploie les mesures techniques |
| **Responsable métier** | Exprime les exigences métier, participe aux décisions |
| **Propriétaire d'actif** | Définit les besoins de protection de ses actifs |

---

## Trois niveaux d'organisation

1. **Stratégique** : orientations, arbitrages majeurs (DG, comités)
2. **Tactique** : politiques, programmes, plans (RSSI)
3. **Opérationnel** : application des mesures, exploitation (DSI, admins)

---

## Mécanismes de gouvernance

**Évaluer** → **Orienter** → **Surveiller** → retour à Évaluer

---

## Cinq principes de gouvernance

1. Alignement stratégique
2. Responsabilité
3. Proportionnalité
4. Transparence
5. Surveillance

---

## Normes et référentiels — Tableau comparatif

| Référentiel | Finalité | Certification ? |
|-------------|----------|----------------|
| **ISO 27014** | Gouvernance de la sécurité | Non |
| **ISO 27001** | Exigences du SMSI | **Oui** |
| **ISO 27002** | Recommandations pour les contrôles | Non |
| **NIST CSF 2.0** | Cadre de cybersécurité (résultats) | Non |
| **COBIT 2019** | Gouvernance et management de l'IT | Non (mais ISACA certifie des personnes) |

---

## NIST CSF 2.0 — Six fonctions

| Fonction | Rôle |
|----------|------|
| **Govern** | Stratégie et gouvernance |
| **Identify** | Actifs et risques |
| **Protect** | Protections |
| **Detect** | Détection |
| **Respond** | Réponse aux incidents |
| **Recover** | Restauration |

> Catégories de GOVERN : GV.OC, GV.RM, GV.RR, GV.PO, GV.OV, GV.SC

---

## COBIT 2019 — Cinq domaines

| Domaine | Nom complet | Nature |
|---------|-------------|--------|
| **EDM** | Evaluate, Direct and Monitor | Gouvernance |
| **APO** | Align, Plan and Organize | Management |
| **BAI** | Build, Acquire and Implement | Management |
| **DSS** | Deliver, Service and Support | Management |
| **MEA** | Monitor, Evaluate and Assess | Management |

---

## Structure indicative d'une PSSI

1. Objet et finalité
2. Périmètre
3. Principes généraux
4. Responsabilités
5. Exigences de sécurité
6. Exceptions
7. Application et contrôle
8. Révision

---

## Critères de qualité d'une exigence PSSI

**C-A-V-A-C** : **C**laire, **A**pplicable, **V**érifiable, **A**ttribuable, **C**ohérente

---

## Processus d'élaboration de la PSSI

**Cadrer** → **Rédiger** → **Consulter** → **Approuver** → **Diffuser et appliquer**

---

## Indicateurs — KPI / KRI / KCI

| Type | Finalité | Exemple |
|------|----------|---------|
| **KPI** | Performance d'un processus | % d'actions correctives dans les délais |
| **KRI** | Évolution du risque | % de comptes privilégiés sans MFA |
| **KCI** | Fonctionnement d'un contrôle | % de comptes couverts par le MFA |

**Formule de couverture MFA** :
$$T_{MFA} = \frac{N_{\text{comptes couverts}}}{N_{\text{comptes concernés}}} \times 100$$

---

## Pilotage — Trois dimensions

1. **Mise en oeuvre** : les mesures sont-elles déployées ?
2. **Conformité** : les exigences sont-elles respectées ?
3. **Efficacité** : les mesures produisent-elles les résultats attendus ?

---

## Traitement du risque résiduel — Options

1. **Accepter** (dans les limites autorisées)
2. **Traiter** (mesures complémentaires)
3. **Escalader** (autorité supérieure)
4. **Réexaminer** (modifier ou abandonner l'activité)

---

## Cycle PDCA (roue de Deming)

| Phase | Action |
|-------|--------|
| **P**lan | Définir objectifs, risques, plan de traitement |
| **D**o | Déployer mesures, former, appliquer procédures |
| **C**heck | Mesurer indicateurs, auditer, examiner écarts |
| **A**ct | Corriger, mettre à jour, ajuster |

---

## Audit de sécurité — Éléments essentiels

Critères → Périmètre → Preuves → Constats → Rapport

> Référence : ISO 19011:2018

---

## Revue de direction (ISO 27001)

Examen périodique du SMSI par la direction : résultats, audits, non-conformités, évolution des risques → décisions d'amélioration.

---

## Pièges d'examen à éviter

| Piège | Réalité |
|-------|---------|
| Le RSSI est le seul responsable de la sécurité | La sécurité est une **responsabilité partagée** ; la direction reste responsable |
| La gouvernance et le management sont identiques | La gouvernance **oriente et surveille** ; le management **planifie et exécute** |
| ISO 27001 = ISO 27002 | 27001 = exigences du SMSI ; 27002 = recommandations pour les contrôles |
| Un indicateur élevé = bonne sécurité | Un indicateur doit être **interprété** dans son contexte |
| Adopter ISO 27001 = être certifié | L'adoption ne signifie pas la certification ; celle-ci nécessite un audit externe |
| La PSSI est un document technique | C'est un document **organisationnel et stratégique** |
| L'acceptation du risque = suppression du risque | Le risque **subsiste** et doit être **surveillé** |
| Le RSSI décide seul de l'acceptation des risques | L'acceptation relève d'une **autorité habilitée** |
| NIST CSF est une norme d'exigences | C'est un **cadre de référence** (pas de certification) |
| Le PDCA ne s'applique qu'une fois | C'est un cycle **itératif** d'amélioration continue |
