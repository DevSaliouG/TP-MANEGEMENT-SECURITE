# Fiche de mémorisation rapide — PCA / PRA / BIA / MTPD / RTO / RPO

## Définitions incontournables

| Terme | Définition courte |
|---|---|
| **Continuité d'activité** | Capacité à poursuivre la fourniture de produits/services à des niveaux acceptables après une perturbation |
| **PCA** | Procédures documentées pour maintenir les activités prioritaires pendant et après une perturbation |
| **PRA** | Moyens et procédures pour restaurer les systèmes, applications, données et infrastructures IT |
| **BIA** | Analyse des conséquences d'une perturbation sur les activités au cours du temps |
| **MTPD** | Durée maximale d'interruption au-delà de laquelle les impacts deviennent inacceptables |
| **RTO** | Délai cible pour reprendre une activité à un niveau minimal acceptable |
| **RPO** | Point dans le temps jusqu'auquel les données doivent être restaurées (perte temporelle maximale admissible) |
| **Résilience** | Capacité à anticiper, répondre, s'adapter et préserver/rétablir les fonctions essentielles |
| **Failover** | Basculement vers un environnement de secours |
| **Failback** | Retour vers l'environnement principal après remise en état |

---

## Relation fondamentale

```
RPO ← [données perdues] → Incident → [délai de reprise] → RTO
                                                              ↓
                                           MTPD (limite inacceptable)

Règle : RTO < MTPD (toujours)
```

---

## Acronymes essentiels

| Acronyme | Signification complète |
|---|---|
| PCA | Plan de Continuité d'Activité |
| PRA | Plan de Reprise d'Activité |
| BIA | Business Impact Analysis (Analyse d'impact sur l'activité) |
| MTPD | Maximum Tolerable Period of Disruption |
| RTO | Recovery Time Objective |
| RPO | Recovery Point Objective |
| SMCA | Système de Management de la Continuité d'Activité |
| SMSI | Système de Management de la Sécurité de l'Information |
| DDoS | Distributed Denial of Service |
| SoD | Segregation of Duties |

---

## PCA vs PRA — Distinction clé

| | PCA | PRA |
|---|---|---|
| **Finalité** | Maintenir les activités | Restaurer les systèmes IT |
| **Orientation** | Métier / organisationnel | Technique |
| **Périmètre** | Processus, personnel, locaux, SI | Applications, données, réseaux |
| **Approche** | Fonctionnement alternatif/dégradé | Restauration / basculement |

---

## Types de sauvegarde

| Type | Copie quoi ? | Avantage | Limite |
|---|---|---|---|
| **Complète** | Tout | Restauration autonome | Volume et durée importants |
| **Incrémentale** | Changements depuis la dernière sauvegarde | Rapide et légère | Restauration nécessite la chaîne complète |
| **Différentielle** | Changements depuis la dernière complète | Plus simple que l'incrémentale | Volume croissant entre deux complètes |
| **Hors ligne/isolée** | Copie protégée du système | Résiste aux compromissions | Délai de restauration potentiellement plus long |

---

## Règle 3-2-1

- **3** copies des données (y compris l'original)
- **2** types de supports/technologies différents
- **1** copie hors site

---

## Sites de secours

| | Froid | Tiède | Chaud |
|---|---|---|---|
| **Préparation** | À configurer | Partiellement prêt | Opérationnel |
| **Délai de reprise** | Long | Intermédiaire | Court |
| **Coût** | Faible | Moyen | Élevé |

---

## Réplication

| | Synchrone | Asynchrone |
|---|---|---|
| **Perte de données** | Minimale (écritures confirmées) | Possible (décalage) |
| **Latence** | Plus élevée | Plus faible |
| **Propage les corruptions ?** | Oui | Oui |

---

## Architectures de redondance

| | Actif-Actif | Actif-Passif |
|---|---|---|
| **En production** | Toutes les instances | Une seule instance |
| **Basculement** | Redistribution automatique | Activation du secours |
| **Complexité** | Coordination élevée | Plus simple |

---

## 6 étapes de la démarche de continuité

1. Comprendre le contexte
2. Analyser les impacts (BIA)
3. Évaluer les risques
4. Définir les stratégies
5. Élaborer les plans (PCA, PRA)
7. Tester et améliorer

---

## 7 étapes de la BIA

1. Définir le périmètre
2. Recueillir les informations
3. Identifier les impacts
4. Analyser les durées
5. Déterminer les exigences (MTPD, RTO, RPO)
6. Analyser les dépendances
7. Valider les résultats

---

## Normes à retenir

| Norme | Objet |
|---|---|
| **ISO 22301** | SMCA — référence centrale pour la continuité d'activité |
| **ISO 22313** | Recommandations pour le management de la continuité |
| **ISO/IEC 27031** | Préparation IT à la continuité |
| **ISO/IEC 27001** | SMSI |
| **ISO/IEC 27005** | Gestion des risques SI |

---

## Événements perturbateurs — catégories

**T**echniques — **C**yber — **P**hysiques — **H**umaines — **E**xternes

(Moyen mnémotechnique : **TCPHE**)

---

## Incident → Sinistre → Crise

| Niveau | Gravité croissante |
|---|---|
| **Incident** | Perturbe un service |
| **Sinistre** | Provoque des dommages importants |
| **Crise** | Exige coordination et décisions exceptionnelles |

---

## Pièges d'examen à éviter

1. **Confondre MTPD et RTO** : le MTPD est la limite métier, le RTO est l'objectif technique de reprise. RTO < MTPD.
2. **Confondre RPO et délai de restauration** : le RPO concerne la perte de données admissible, pas le temps de restauration.
3. **Penser que PCA = PRA** : le PCA est métier/organisationnel, le PRA est technique/IT.
4. **Penser que réplication = sauvegarde** : la réplication propage aussi les corruptions.
5. **Définir les RTO à partir des capacités techniques** au lieu des besoins métier.
6. **Penser qu'un site chaud garantit un RTO court** : cela dépend aussi de la conception et des tests.
7. **Oublier que la BIA ne remplace pas l'évaluation des risques** (et inversement).
8. **Confondre continuité et disponibilité permanente** : la continuité vise un niveau acceptable, pas nécessairement le niveau nominal.
