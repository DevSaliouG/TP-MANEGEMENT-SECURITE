#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Fix missing French accents in G09 Word document."""

import re
from docx import Document
from docx.shared import RGBColor, Pt
from copy import deepcopy

# Comprehensive dictionary: unaccented -> accented (lowercase form)
# Applied case-insensitively, result preserves original case pattern
CORRECTIONS = {
    # A
    "academique": "académique",
    "academiques": "académiques",
    "acces": "accès",
    "activite": "activité",
    "activites": "activités",
    "adequat": "adéquat",
    "adequate": "adéquate",
    "administration": "administration",  # no accent needed
    "agregee": "agrégée",
    "alertes": "alertes",  # no accent
    "amelioration": "amélioration",
    "ameliorations": "améliorations",
    "ameliore": "amélioré",
    "amelioree": "améliorée",
    "ameliorer": "améliorer",
    "analyse": "analyse",  # no accent
    "analyser": "analyser",  # no accent
    "annee": "année",
    "annees": "années",
    "anterieur": "antérieur",
    "anterieure": "antérieure",
    "appele": "appelé",
    "approbateur": "approbateur",  # no accent
    "approbation": "approbation",  # no accent
    "apprecier": "apprécier",
    "appreciation": "appréciation",
    "assuree": "assurée",
    "attaque": "attaque",  # no accent
    "attaquant": "attaquant",  # no accent
    "atteinte": "atteinte",  # no accent
    "atteintes": "atteintes",
    "authentification": "authentification",  # no accent needed
    "autorisee": "autorisée",
    "autorisees": "autorisées",
    "autorite": "autorité",
    "autorites": "autorités",

    # B
    "basculement": "basculement",  # no accent

    # C
    "capacite": "capacité",
    "capacites": "capacités",
    "caracteristique": "caractéristique",
    "caracteristiques": "caractéristiques",
    "cible": "cible",  # no accent
    "cles": "clés",
    "coherence": "cohérence",
    "coherent": "cohérent",
    "coherente": "cohérente",
    "complementaire": "complémentaire",
    "complementaires": "complémentaires",
    "complete": "complète",
    "completement": "complètement",
    "complexite": "complexité",
    "compromission": "compromission",  # no accent
    "concretiser": "concrétiser",
    "conditionnellement": "conditionnellement",  # no accent
    "configuration": "configuration",  # no accent
    "conformite": "conformité",
    "conformites": "conformités",
    "consequence": "conséquence",
    "consequences": "conséquences",
    "controle": "contrôle",
    "controles": "contrôles",
    "controlee": "contrôlée",
    "controlees": "contrôlées",
    "controler": "contrôler",
    "confidentialite": "confidentialité",
    "continuite": "continuité",
    "continuites": "continuités",
    "correle": "corrélé",
    "cote": "côté",
    "cotation": "cotation",  # no accent
    "cotations": "cotations",
    "creee": "créée",
    "crees": "créés",
    "cree": "créé",
    "creer": "créer",
    "criticite": "criticité",
    "criticites": "criticités",
    "cumulatives": "cumulatives",  # no accent

    # D
    "demarche": "démarche",
    "demarches": "démarches",
    "defaillance": "défaillance",
    "defaillances": "défaillances",
    "defini": "défini",
    "definie": "définie",
    "definies": "définies",
    "definir": "définir",
    "definition": "définition",
    "definitions": "définitions",
    "deploiement": "déploiement",
    "deploiements": "déploiements",
    "deploye": "déployé",
    "deployee": "déployée",
    "deployer": "déployer",
    "depasse": "dépasse",
    "depasser": "dépasser",
    "dependance": "dépendance",
    "dependances": "dépendances",
    "dependant": "dépendant",
    "desactivation": "désactivation",
    "designee": "désignée",
    "designe": "désigné",
    "designation": "désignation",
    "detecte": "détecté",
    "detectees": "détectées",
    "detecter": "détecter",
    "detection": "détection",
    "determine": "déterminé",
    "determinee": "déterminée",
    "determiner": "déterminer",
    "depassement": "dépassement",
    "difference": "différence",
    "differences": "différences",
    "differente": "différente",
    "differentes": "différentes",
    "different": "différent",
    "differents": "différents",
    "disponibilite": "disponibilité",
    "disponibilites": "disponibilités",
    "documentes": "documentés",
    "documentee": "documentée",
    "documentees": "documentées",
    "dossier": "dossier",  # no accent
    "duree": "durée",
    "durees": "durées",

    # E
    "ecart": "écart",
    "ecarts": "écarts",
    "echelle": "échelle",
    "echelles": "échelles",
    "echec": "échec",
    "etablissement": "établissement",
    "etablissements": "établissements",
    "efficace": "efficace",  # no accent
    "efficacite": "efficacité",
    "elaboration": "élaboration",
    "elabore": "élaboré",
    "elaborees": "élaborées",
    "element": "élément",
    "elements": "éléments",
    "eleve": "élevé",
    "elevee": "élevée",
    "elevees": "élevées",
    "eleves": "élevés",
    "emetteur": "émetteur",
    "entreprise": "entreprise",  # no accent
    "equipe": "équipe",
    "equipes": "équipes",
    "etablir": "établir",
    "etat": "état",
    "etats": "états",
    "etape": "étape",
    "etapes": "étapes",
    "etudiant": "étudiant",
    "etudiants": "étudiants",
    "evaluation": "évaluation",
    "evaluations": "évaluations",
    "evalue": "évalué",
    "evaluee": "évaluée",
    "evaluees": "évaluées",
    "evaluer": "évaluer",
    "evenement": "événement",
    "evenements": "événements",
    "evidemment": "évidemment",
    "evident": "évident",
    "evolution": "évolution",
    "evolutions": "évolutions",
    "exigence": "exigence",  # no accent
    "exigences": "exigences",
    "exercice": "exercice",  # no accent
    "exercices": "exercices",
    "exploitation": "exploitation",  # no accent
    "externe": "externe",  # no accent

    # F
    "faisabilite": "faisabilité",
    "formulaire": "formulaire",  # no accent
    "frequence": "fréquence",
    "frequences": "fréquences",
    "frequent": "fréquent",
    "frequente": "fréquente",

    # G
    "generalisation": "généralisation",
    "generaliser": "généraliser",
    "genere": "généré",
    "generee": "générée",
    "gestion": "gestion",  # no accent
    "gouvernance": "gouvernance",  # no accent

    # H
    "hebergement": "hébergement",
    "heberge": "hébergé",
    "hierarchique": "hiérarchique",
    "hierarchiquement": "hiérarchiquement",
    "hypothese": "hypothèse",
    "hypotheses": "hypothèses",

    # I
    "identification": "identification",  # no accent
    "identifie": "identifié",
    "identifiee": "identifiée",
    "identifiees": "identifiées",
    "identifies": "identifiés",
    "identifier": "identifier",  # no accent
    "independance": "indépendance",
    "independant": "indépendant",
    "independante": "indépendante",
    "independantes": "indépendantes",
    "inegalite": "inégalité",
    "incompatibilite": "incompatibilité",
    "informatique": "informatique",  # no accent
    "infrastructure": "infrastructure",  # no accent
    "integralite": "intégralité",
    "integre": "intègre",
    "integree": "intégrée",
    "integrees": "intégrées",
    "integrer": "intégrer",
    "integrite": "intégrité",
    "interesse": "intéressé",
    "interessee": "intéressée",

    # J
    "journalisation": "journalisation",  # no accent

    # L
    "lacune": "lacune",  # no accent
    "lacunes": "lacunes",

    # M
    "maitrise": "maîtrise",
    "maîtriser": "maîtriser",
    "maitrisee": "maîtrisée",
    "management": "management",  # no accent
    "matiere": "matière",
    "matieres": "matières",
    "materiel": "matériel",
    "materielle": "matérielle",
    "materielles": "matérielles",
    "materialise": "matérialisé",
    "materialisee": "matérialisée",
    "materialisees": "matérialisées",
    "mecanisme": "mécanisme",
    "mecanismes": "mécanismes",
    "mesure": "mesure",  # no accent
    "mesures": "mesures",
    "metier": "métier",
    "metiers": "métiers",
    "methode": "méthode",
    "methodes": "méthodes",
    "minimale": "minimale",  # no accent
    "minimales": "minimales",
    "mise": "mise",  # no accent
    "modele": "modèle",
    "modeles": "modèles",

    # N
    "necessite": "nécessite",
    "necessaire": "nécessaire",
    "necessaires": "nécessaires",
    "numerique": "numérique",
    "numeriques": "numériques",

    # O
    "objectif": "objectif",  # no accent
    "objectifs": "objectifs",
    "operationnel": "opérationnel",
    "operationnelle": "opérationnelle",
    "operationnels": "opérationnels",
    "operationnelles": "opérationnelles",
    "organisation": "organisation",  # no accent
    "organisations": "organisations",
    "organisationnel": "organisationnel",  # no accent
    "organisationnelle": "organisationnelle",
    "organisationnelles": "organisationnelles",

    # P
    "pedagogique": "pédagogique",
    "pedagogiques": "pédagogiques",
    "perimetre": "périmètre",
    "perimetres": "périmètres",
    "perte": "perte",  # no accent
    "planifie": "planifié",
    "planifiee": "planifiée",
    "politique": "politique",  # no accent
    "politiques": "politiques",
    "presente": "présente",
    "presentee": "présentée",
    "presenter": "présenter",
    "presentation": "présentation",
    "presente": "présente",
    "preventif": "préventif",
    "prevention": "prévention",
    "prevu": "prévu",
    "prevue": "prévue",
    "prevues": "prévues",
    "prevus": "prévus",
    "priorite": "priorité",
    "priorites": "priorités",
    "proactive": "proactive",  # no accent
    "procedure": "procédure",
    "procedures": "procédures",
    "processus": "processus",  # no accent
    "propose": "proposé",
    "proposee": "proposée",
    "proposees": "proposées",
    "protection": "protection",  # no accent
    "proteger": "protéger",
    "protege": "protégé",
    "protegee": "protégée",
    "publique": "publique",  # no accent

    # Q
    "qualite": "qualité",
    "qualites": "qualités",

    # R
    "realisable": "réalisable",
    "realise": "réalisé",
    "realisee": "réalisée",
    "realisees": "réalisées",
    "realiser": "réaliser",
    "recommendation": "recommandation",
    "recommandation": "recommandation",  # no accent
    "recommandations": "recommandations",
    "reduite": "réduite",
    "reduire": "réduire",
    "reduction": "réduction",
    "reductions": "réductions",
    "reelle": "réelle",
    "reelles": "réelles",
    "reellement": "réellement",
    "referentiel": "référentiel",
    "referentiels": "référentiels",
    "regle": "règle",
    "regles": "règles",
    "reglementaire": "réglementaire",
    "reglementaires": "réglementaires",
    "reprise": "reprise",  # no accent
    "reponse": "réponse",
    "reponses": "réponses",
    "replication": "réplication",
    "replique": "répliqué",
    "repliquee": "répliquée",
    "resilience": "résilience",
    "responsabilite": "responsabilité",
    "responsabilites": "responsabilités",
    "resultat": "résultat",
    "resultats": "résultats",
    "revue": "revue",  # no accent (noun)
    "revision": "révision",
    "revisions": "révisions",
    "risque": "risque",  # no accent
    "risques": "risques",

    # S
    "schema": "schéma",
    "schemas": "schémas",
    "securise": "sécurisé",
    "securisee": "sécurisée",
    "securises": "sécurisés",
    "securiser": "sécuriser",
    "securite": "sécurité",
    "securites": "sécurités",
    "senegal": "Sénégal",
    "specialite": "Spécialité",
    "specialites": "Spécialités",
    "strategie": "stratégie",
    "strategies": "stratégies",
    "strategique": "stratégique",
    "strategiques": "stratégiques",
    "subordonné": "subordonné",  # already correct
    "subordonne": "subordonné",
    "superieur": "supérieur",
    "superieure": "supérieure",
    "surete": "sûreté",
    "systematique": "systématique",
    "systematiquement": "systématiquement",
    "systeme": "système",
    "systemes": "systèmes",

    # T
    "tracabilite": "traçabilité",
    "traçabilite": "traçabilité",
    "technique": "technique",  # no accent
    "techniques": "techniques",

    # U
    "universite": "université",
    "universites": "universités",

    # V
    "validee": "validée",
    "validees": "validées",
    "verifie": "vérifié",
    "verifiee": "vérifiée",
    "verifiees": "vérifiées",
    "verifier": "vérifier",
    "verification": "vérification",
    "verifications": "vérifications",
    "vulnerabilite": "vulnérabilité",
    "vulnerabilites": "vulnérabilités",
}

def apply_corrections(text):
    """Apply all accent corrections to a text string."""
    if not text:
        return text

    result = text

    # Apply word-level corrections
    for wrong, correct in CORRECTIONS.items():
        # Create a case-insensitive pattern with word boundary
        pattern = r'\b' + re.escape(wrong) + r'\b'

        def replace_case(match):
            original = match.group(0)
            # Determine case pattern
            if original.isupper():
                return correct.upper()
            elif original[0].isupper() and original[1:].islower():
                return correct.capitalize()
            elif original[0].isupper():
                # Title case with mixed content
                return correct[0].upper() + correct[1:]
            else:
                return correct

        result = re.sub(pattern, replace_case, result, flags=re.IGNORECASE)

    # Also fix "Senegal" specifically
    result = re.sub(r'\bSenegal\b', 'Sénégal', result)
    result = re.sub(r'\bsenegal\b', 'sénégal', result)
    result = re.sub(r'\bSENEGAL\b', 'SÉNÉGAL', result)

    # Fix "Specialite" in cover page context
    result = re.sub(r'\bSpecialite\b', 'Spécialité', result)
    result = re.sub(r'\bspecialite\b', 'spécialité', result)

    # Fix "DICT" compound words
    result = result.replace('Confidentialite', 'Confidentialité')
    result = result.replace('Integrite', 'Intégrité')
    result = result.replace('Disponibilite', 'Disponibilité')
    result = result.replace('Tracabilite', 'Traçabilité')

    # Fix "employes"
    result = re.sub(r'\bemployes\b', 'employés', result, flags=re.IGNORECASE)
    result = re.sub(r'\bEmployes\b', 'Employés', result)

    # Fix "etudiants"
    result = re.sub(r'\betudiants\b', 'étudiants', result, flags=re.IGNORECASE)
    result = re.sub(r'\bEtudiants\b', 'Étudiants', result)

    # Fix "etablissement"
    result = re.sub(r'\betablissement\b', 'établissement', result, flags=re.IGNORECASE)
    result = re.sub(r'\bEtablissement\b', 'Établissement', result)

    # Fix "premiere" and similar
    result = re.sub(r'\bpremiere\b', 'première', result, flags=re.IGNORECASE)
    result = re.sub(r'\bPremiere\b', 'Première', result)

    # Fix "integratif"
    result = re.sub(r'\bintegratif\b', 'intégratif', result, flags=re.IGNORECASE)
    result = re.sub(r'\bIntegratif\b', 'Intégratif', result)

    # Fix common compound words
    result = result.replace("d'activite", "d'activité")
    result = result.replace("d'Activite", "d'Activité")
    result = result.replace("de securite", "de sécurité")
    result = result.replace("de Securite", "de Sécurité")
    result = result.replace("la securite", "la sécurité")
    result = result.replace("La securite", "La sécurité")
    result = result.replace("la Securite", "la Sécurité")
    result = result.replace("La Securite", "La Sécurité")

    # Second pass - remaining words
    extra = {
        "donnee": "donnée", "donnees": "données",
        "synthetique": "synthétique", "synthetiques": "synthétiques",
        "synthese": "synthèse",
        "identite": "identité", "identites": "identités",
        "delegue": "délégué", "deleguee": "déléguée", "delegues": "délégués",
        "prealable": "préalable", "prealables": "préalables",
        "portee": "portée", "portees": "portées",
        "deliberee": "délibérée", "deliberees": "délibérées",
        "delibere": "délibéré", "deliberer": "délibérer",
        "cloture": "clôture", "cloturer": "clôturer",
        "corrigee": "corrigée", "corrigees": "corrigées",
        "corrige": "corrigé", "corriger": "corriger",
        "estimee": "estimée", "estimees": "estimées",
        "estime": "estimé", "estimer": "estimer",
        "attendue": "attendue",
        "deliberee": "délibérée",
        "retenue": "retenue",
        "retenues": "retenues",
        "retenu": "retenu",
        "obtenus": "obtenus",
        "obtenue": "obtenue",
        "totale": "totale",
        "totales": "totales",
        "totalement": "totalement",
        "partielle": "partielle",
        "partielles": "partielles",
        "partiellement": "partiellement",
        "finale": "finale",
        "finales": "finales",
        "finalement": "finalement",
        "officiels": "officiels",
        "officielle": "officielle",
        "officielles": "officielles",
        "officiellement": "officiellement",
        "signature": "signature",
        "signatures": "signatures",
        "signé": "signé",
        "signes": "signés",
        "requisition": "réquisition",
        "requis": "requis",
        "requise": "requise",
        "requises": "requises",
        "precedent": "précédent",
        "precedente": "précédente",
        "precedentes": "précédentes",
        "precedents": "précédents",
        "precedemment": "précédemment",
        "suivant": "suivant",
        "conserver": "conserver",
        "conserve": "conservé",
        "conservee": "conservée",
        "conservees": "conservées",
        "necessairement": "nécessairement",
        "directeur": "directeur",
        "directeurs": "directeurs",
        "directement": "directement",
        "indirectement": "indirectement",
        "initialement": "initialement",
        "progressivement": "progressivement",
        "interne": "interne",
        "internes": "internes",
        "externe": "externe",
        "externes": "externes",
        "partage": "partage",
        "partages": "partages",
        "cree": "créé",
        "creee": "créée",
        "crees": "créés",
        "creees": "créées",
        "prete": "prête",
        "pretes": "prêtes",
        "arrete": "arrêté",
        "arretee": "arrêtée",
        "maturite": "maturité",
        "maturites": "maturités",
        "perpetuite": "perpétuité",
        "surete": "sûreté",
        "acuite": "acuité",
        "fluidite": "fluidité",
        "perennite": "pérennité",
        "equitable": "équitable",
        "equitablement": "équitablement",
        "decrit": "décrit",
        "decrite": "décrite",
        "decrites": "décrites",
        "decrits": "décrits",
        "decrire": "décrire",
        "description": "description",
        "descriptions": "descriptions",
        "adequatement": "adéquatement",
        "objectivement": "objectivement",
        "globalement": "globalement",
        "rapidement": "rapidement",
        "efficacement": "efficacement",
        "concernee": "concernée",
        "concernees": "concernées",
        "concerne": "concerné",
        "concernes": "concernés",
    }
    for wrong, correct in extra.items():
        pattern = r'\b' + re.escape(wrong) + r'\b'
        def make_replacer(c):
            def replace_case(match):
                original = match.group(0)
                if original.isupper():
                    return c.upper()
                elif original[0].isupper():
                    return c[0].upper() + c[1:]
                return c
            return replace_case
        result = re.sub(pattern, make_replacer(correct), result, flags=re.IGNORECASE)

    # Fix "d'Identite" specifically
    result = result.replace("d'Identite", "d'Identité")
    result = result.replace("d'identite", "d'identité")

    return result


def fix_paragraph_runs(para):
    """Fix accents in all runs of a paragraph."""
    for run in para.runs:
        if run.text:
            corrected = apply_corrections(run.text)
            if corrected != run.text:
                run.text = corrected


def fix_document_accents(filepath):
    doc = Document(filepath)

    changes = 0

    # Fix all paragraphs
    for para in doc.paragraphs:
        original = para.text
        fix_paragraph_runs(para)
        if para.text != original:
            changes += 1

    # Fix all table cells
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                for para in cell.paragraphs:
                    original = para.text
                    fix_paragraph_runs(para)
                    if para.text != original:
                        changes += 1

    output_path = filepath
    doc.save(output_path)
    print(f"Corrections appliquées : {changes} éléments modifiés")
    print(f"Fichier sauvegardé : {output_path}")

    # Verify no remaining common errors
    all_text = ' '.join(p.text for p in doc.paragraphs)
    errors_found = []
    for w in ['securite', 'activite', 'continuite', 'systeme', 'methode', 'universite',
              'vulnerabilite', 'disponibilite', 'integrite', 'resilience', 'strategie',
              'perimetre', 'conformite', 'deploiement', 'referentiel', 'procedure']:
        pattern = r'\b' + w + r'\b'
        if re.search(pattern, all_text, re.IGNORECASE):
            errors_found.append(w)

    if errors_found:
        print(f"Mots potentiellement encore sans accents : {errors_found}")
    else:
        print("Vérification : aucun mot manquant d'accent détecté.")

    return changes


if __name__ == '__main__':
    fix_document_accents('/home/s4liou/Documents/Cours_Master_2/Security_Management/G09_Rapport_Management_Securite.docx')
