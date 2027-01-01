# Fiche de mémorisation rapide — Risques informatiques

## Formules essentielles

- **R = V × I** (approche semi-quantitative) — V : vraisemblance (1-4), I : impact (1-4), R : criticité (1-16)
- **R = P × I** (approche quantitative) — P : probabilité (0-1), I : impact monétaire ou temporel

## Échelles de cotation

### Vraisemblance (V)

| 1 — Faible | 2 — Modérée | 3 — Élevée | 4 — Très élevée |
|---|---|---|---|

### Impact (I)

| 1 — Mineur | 2 — Modéré | 3 — Majeur | 4 — Critique |
|---|---|---|---|

## Matrice de criticité (V × I)

```
        I=1   I=2   I=3   I=4
V=4  |  4  |  8  | 12  | 16  |
V=3  |  3  |  6  |  9  | 12  |
V=2  |  2  |  4  |  6  |  8  |
V=1  |  1  |  2  |  3  |  4  |
```

## Seuils de criticité

| 1-3 : Faible (acceptable) | 4-6 : Modéré (à surveiller) | 8-9 : Élevé (traitement prioritaire) | 12-16 : Critique (traitement urgent) |
|---|---|---|---|

## Cinq composantes d'un risque

**A**ctif → **M**enace → **V**ulnérabilité → **É**vénement redouté → **C**onséquence

## Deux types de risque

- **Risque inhérent** = avant mesures de mitigation
- **Risque résiduel** = après mesures de mitigation (doit être accepté formellement)

## Quatre stratégies de traitement

| **Réduire** | **Accepter** | **Transférer** | **Éviter** |
|---|---|---|---|
| Mesures de mitigation | Décision autorisée | Cyberassurance, externalisation | Suppression de l'activité |

## Processus ISO/IEC 27005 (4 phases)

1. **Définition du contexte** et des critères (périmètre, critères d'impact, de vraisemblance, d'acceptation)
2. **Appréciation des risques** : Identification → Analyse → Évaluation
3. **Traitement des risques** (plan de traitement + acceptation du risque résiduel)
4. **Surveillance et réexamen**

## Distinction analyser / évaluer / traiter

- **Analyser** = estimer le niveau (V × I)
- **Évaluer** = comparer aux critères d'acceptabilité
- **Traiter** = choisir et mettre en œuvre une réponse

## Famille ISO 27000 — Rôles

| **ISO 27001** | **ISO 27002** | **ISO 27005** | **ISO 31000** |
|---|---|---|---|
| Exigences du SMSI | Recommandations mesures/contrôles | Gestion des risques SI | Management des risques (tous domaines) |

## EBIOS Risk Manager — 5 ateliers

| N° | Atelier | Contenu clé |
|---|---|---|
| 1 | **Cadrage et socle de sécurité** | Valeurs métier, biens supports, événements redoutés, socle de sécurité, écarts |
| 2 | **Sources de risque** | Couples source de risque / objectif visé |
| 3 | **Scénarios stratégiques** | Chemins d'attaque de haut niveau, écosystème (prestataires) |
| 4 | **Scénarios opérationnels** | Étapes techniques détaillées (reconnaissance → exploitation → action) |
| 5 | **Traitement du risque** | Mesures de sécurité, risque résiduel, suivi |

## MEHARI — Concepts clés

### Trois niveaux de risque temporels

- **Risque intrinsèque** = sans aucune mesure
- **Risque actuel** = avec les mesures en place
- **Risque futur** = après mesures complémentaires envisagées

### Quatre fonctions des mesures de sécurité

| **Dissuasion** | **Prévention** | **Confinement** | **Palliation** |
|---|---|---|---|
| Décourager | Empêcher | Limiter la propagation | Restaurer |

### Échelle de gravité MEHARI

| 1 — Mineure | 2 — Modérée | 3 — Majeure | 4 — Critique |
|---|---|---|---|

## Pièges à éviter

- Un score de vraisemblance de 3/4 ≠ probabilité de 75 %
- Le risque résiduel n'est jamais automatiquement nul
- L'acceptation d'un risque nécessite une autorité habilitée et une documentation
- Un impact critique (4) peut justifier un traitement prioritaire même si le score global R est inférieur à un autre risque
- ISO 27005 est un cadre de recommandations, pas une méthode opérationnelle détaillée
- EBIOS RM se concentre sur les menaces intentionnelles ; MEHARI évalue aussi les services de sécurité existants
- La matrice de criticité est un outil conventionnel de cotation, pas un calcul de perte financière

## Acronymes

| Sigle | Signification |
|---|---|
| ANSSI | Agence Nationale de la Sécurité des Systèmes d'Information |
| CLUSIF | Club de la Sécurité de l'Information Français |
| SMSI | Système de Management de la Sécurité de l'Information |
| MFA | Multi-Factor Authentication (authentification multifacteur) |
| IDS | Intrusion Detection System |
| IPS | Intrusion Prevention System |
| EBIOS | Expression des Besoins et Identification des Objectifs de Sécurité |
| MEHARI | Méthode Harmonisée d'Analyse de Risques |
