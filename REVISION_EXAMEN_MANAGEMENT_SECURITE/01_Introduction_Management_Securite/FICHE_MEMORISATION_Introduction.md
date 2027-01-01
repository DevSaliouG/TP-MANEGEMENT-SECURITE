# Fiche de mémorisation rapide — Introduction au management de la sécurité

## Acronymes essentiels

| Acronyme | Signification |
|---|---|
| **CIA** | Confidentiality, Integrity, Availability (Confidentialité, Intégrité, Disponibilité) |
| **SI** | Système d'Information |
| **SSI** | Sécurité des Systèmes d'Information |
| **RSSI** | Responsable de la Sécurité des Systèmes d'Information |
| **CISO** | Chief Information Security Officer (équivalent anglais du RSSI) |
| **DSI** | Directeur / Direction des Systèmes d'Information |
| **MFA** | Multi-Factor Authentication (Authentification multifacteur) |
| **DDoS** | Distributed Denial of Service (Déni de service distribué) |

---

## Définitions incontournables

- **Sécurité de l'information** : préserver la confidentialité, l'intégrité et la disponibilité de l'information (tout support).
- **Sécurité informatique** : protection des matériels, logiciels, réseaux et données numériques.
- **SSI** : protection globale du SI (technologies + personnes + processus).
- **Management de la sécurité** : organiser, diriger, maîtriser et améliorer les activités de protection de l'information.
- **Actif** : tout élément ayant une valeur pour l'organisation et nécessitant une protection.
- **Menace** : cause potentielle d'un événement susceptible de porter atteinte à la sécurité.
- **Vulnérabilité** : faiblesse pouvant être exploitée par une menace.
- **Incident de sécurité** : événement compromettant la confidentialité, l'intégrité ou la disponibilité.

---

## Triade CIA — Résumé express

| Propriété | Garantir que... | Violation type |
|---|---|---|
| **Confidentialité** | L'information n'est accessible qu'aux autorisés | Accès non autorisé à des données |
| **Intégrité** | L'information est exacte et non modifiée | Modification frauduleuse d'une note |
| **Disponibilité** | L'information est accessible au bon moment | Plateforme inaccessible par attaque DDoS |

**Propriétés complémentaires** : authenticité, traçabilité, non-répudiation.

---

## Distinction sécurité de l'information / informatique / SSI

```
Sécurité de l'information (le plus large : tout support)
  └── SSI (SI complet : techno + personnes + processus)
       └── Sécurité informatique (matériels, logiciels, réseaux, données numériques)
```

---

## Actifs essentiels vs actifs supports

| Actifs essentiels | Actifs supports |
|---|---|
| Informations et activités métier indispensables | Ressources techniques et humaines permettant leur fonctionnement |
| Ex. : dossiers étudiants, processus d'inscription | Ex. : serveurs, applications, administrateurs |

**Règle** : une défaillance d'un actif support peut compromettre un actif essentiel.

---

## Attaques et propriétés CIA affectées

| Attaque | CIA affectée |
|---|---|
| **Interception** | **C** onfidentialité |
| **Interruption** | **D** isponibilité |
| **Modification** | **I** ntégrité |
| **Fabrication** | **I** ntégrité / Authenticité |

**Moyen mnémotechnique** : **I**nterception → **C**, **I**nterruption → **D**, **M**odification → **I**, **F**abrication → **I/A**

---

## Origines des éléments perturbateurs

| Origine | Exemples |
|---|---|
| Technique | Panne matérielle, défaillance logicielle |
| Humaine | Erreur, fraude, intrusion, sabotage |
| Naturelle | Inondation, séisme, foudre, incendie |

EP = EP_T ∪ EP_H ∪ EP_N (les origines peuvent se combiner)

---

## Conséquences d'un incident — 5 catégories

1. **Opérationnelle** — interruption / dégradation des activités
2. **Financière** — pertes économiques et coûts de restauration
3. **Juridique** — non-respect d'obligations légales / contractuelles
4. **Réputationnelle** — perte de confiance
5. **Informationnelle** — divulgation, altération ou perte de données

---

## Acteurs et rôles — Tableau de synthèse

| Acteur | Rôle clé |
|---|---|
| **Direction générale** | Oriente, alloue, arbitre |
| **RSSI** | Conseille, coordonne, suit, propose |
| **DSI** | Exploite, déploie, maintient |
| **Administrateurs** | Configurent, supervisent, mettent à jour |
| **Utilisateurs** | Respectent les consignes, signalent les anomalies |
| **Prestataires** | Respectent les obligations contractuelles |

---

## Pièges courants à l'examen

1. **Ne pas confondre** sécurité de l'information (tout support) et sécurité informatique (numérique seulement).
2. **La SSI** englobe la sécurité informatique mais est plus large (personnes + processus).
3. **Le management** ne remplace pas la technique : il la cadre (objectifs, priorités, responsabilités).
4. Un **actif** n'est pas forcément un équipement — une compétence ou un processus est aussi un actif.
5. **Interception** ≠ Interruption : l'interception affecte la confidentialité, l'interruption affecte la disponibilité.
6. **Fabrication** affecte l'intégrité et l'authenticité, pas la confidentialité.
7. Un seul incident peut compromettre **plusieurs propriétés CIA** à la fois.
8. Le **RSSI** coordonne et conseille, mais c'est la **Direction** qui décide et alloue les ressources.
9. La sécurité est une **responsabilité partagée**, pas uniquement technique.
10. Une **vulnérabilité** seule ne constitue pas un risque — il faut une menace pour l'exploiter.
