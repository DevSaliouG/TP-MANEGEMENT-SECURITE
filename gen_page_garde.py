#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Remplace la page de garde du rapport G09 par une page de garde
inspirée du modèle rapport_tp4.pdf.
Contraintes : pas de ligne de séparation, pas de longs tirets (—).
"""

from docx import Document
from docx.shared import Pt, Cm, RGBColor, Emu
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_ALIGN_VERTICAL
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from lxml import etree
import copy

INPUT  = '/home/s4liou/Documents/Cours_Master_2/Security_Management/G09_Rapport_Management_Securite.docx'
OUTPUT = '/home/s4liou/Documents/Cours_Master_2/Security_Management/G09_Rapport_Management_Securite.docx'

def set_para_spacing(para, before=0, after=0, line=None):
    pPr = para._p.get_or_add_pPr()
    spacing = OxmlElement('w:spacing')
    spacing.set(qn('w:before'), str(before))
    spacing.set(qn('w:after'), str(after))
    if line:
        spacing.set(qn('w:line'), str(line))
        spacing.set(qn('w:lineRule'), 'exact')
    pPr.append(spacing)

def add_run_fmt(para, text, size=12, bold=False, italic=False,
                color=None, font='Times New Roman', align=None):
    if align:
        para.alignment = align
    run = para.add_run(text)
    run.font.name = font
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    if color:
        run.font.color.rgb = RGBColor(*color)
    return run

def add_border_to_para(para, border_color='000000', border_sz=4):
    """Ajoute une bordure de cadre à un paragraphe (simuler encadré)."""
    pPr = para._p.get_or_add_pPr()
    pBdr = OxmlElement('w:pBdr')
    for side in ['top', 'left', 'bottom', 'right']:
        bdr = OxmlElement(f'w:{side}')
        bdr.set(qn('w:val'), 'single')
        bdr.set(qn('w:sz'), str(border_sz))
        bdr.set(qn('w:space'), '4')
        bdr.set(qn('w:color'), border_color)
        pBdr.append(bdr)
    pPr.append(pBdr)

def set_page_border(doc):
    """Ajoute une bordure de page entière à la première section."""
    section = doc.sections[0]
    sectPr = section._sectPr
    pgBorders = OxmlElement('w:pgBorders')
    pgBorders.set(qn('w:offsetFrom'), 'page')
    for side in ['top', 'left', 'bottom', 'right']:
        border = OxmlElement(f'w:{side}')
        border.set(qn('w:val'), 'single')
        border.set(qn('w:sz'), '12')
        border.set(qn('w:space'), '24')
        border.set(qn('w:color'), '000000')
        pgBorders.append(border)
    # Insert before sectPr ends
    sectPr.append(pgBorders)

def clear_first_page(doc):
    """Supprime tous les paragraphes de la première section (page de garde)."""
    # Trouver le premier saut de page et tout supprimer avant
    body = doc.element.body
    paras = list(body)

    # Trouver l'index du premier page break
    pagebreak_idx = None
    for i, elem in enumerate(paras):
        xml_str = etree.tostring(elem, encoding='unicode')
        if 'w:lastRenderedPageBreak' in xml_str or (
            'w:type' in xml_str and 'w:val="page"' in xml_str and 'w:br' in xml_str
        ):
            pagebreak_idx = i
            break

    if pagebreak_idx is None:
        # Chercher par heading 1
        for i, elem in enumerate(paras):
            xml_str = etree.tostring(elem, encoding='unicode')
            if 'Heading 1' in xml_str or 'heading 1' in xml_str.lower():
                pagebreak_idx = i
                break

    if pagebreak_idx is None:
        pagebreak_idx = min(15, len(paras) - 1)

    # Supprimer les éléments avant le saut de page
    to_remove = list(paras[:pagebreak_idx])
    for elem in to_remove:
        body.remove(elem)

    return pagebreak_idx

def build_cover_page(doc):
    """Construit la nouvelle page de garde et l'insère au début du document."""
    body = doc.element.body

    def new_para(text='', size=12, bold=False, italic=False, align=WD_ALIGN_PARAGRAPH.CENTER,
                 before=0, after=80, color=None, font='Times New Roman', line=None):
        """Crée et insère un paragraphe au début du body."""
        para = OxmlElement('w:p')
        pPr = OxmlElement('w:pPr')

        # Alignment
        jc = OxmlElement('w:jc')
        align_map = {
            WD_ALIGN_PARAGRAPH.CENTER: 'center',
            WD_ALIGN_PARAGRAPH.LEFT: 'left',
            WD_ALIGN_PARAGRAPH.RIGHT: 'right',
            WD_ALIGN_PARAGRAPH.JUSTIFY: 'both',
        }
        jc.set(qn('w:val'), align_map.get(align, 'center'))
        pPr.append(jc)

        # Spacing
        spacing = OxmlElement('w:spacing')
        spacing.set(qn('w:before'), str(before))
        spacing.set(qn('w:after'), str(after))
        if line:
            spacing.set(qn('w:line'), str(line))
            spacing.set(qn('w:lineRule'), 'exact')
        pPr.append(spacing)
        para.append(pPr)

        if text:
            r = OxmlElement('w:r')
            rPr = OxmlElement('w:rPr')
            # Font
            rFonts = OxmlElement('w:rFonts')
            rFonts.set(qn('w:ascii'), font)
            rFonts.set(qn('w:hAnsi'), font)
            rPr.append(rFonts)
            # Size
            sz = OxmlElement('w:sz')
            sz.set(qn('w:val'), str(int(size * 2)))
            szCs = OxmlElement('w:szCs')
            szCs.set(qn('w:val'), str(int(size * 2)))
            rPr.append(sz)
            rPr.append(szCs)
            # Bold
            if bold:
                b = OxmlElement('w:b')
                rPr.append(b)
            # Italic
            if italic:
                it = OxmlElement('w:i')
                rPr.append(it)
            # Color
            if color:
                clr = OxmlElement('w:color')
                clr.set(qn('w:val'), color)
                rPr.append(clr)
            r.append(rPr)
            t = OxmlElement('w:t')
            t.set('{http://www.w3.org/XML/1998/namespace}space', 'preserve')
            t.text = text
            r.append(t)
            para.append(r)

        return para

    def new_para_box(lines, size=12, bold=False, border_sz=8):
        """Crée un paragraphe encadré (simulant le cadre titre)."""
        paras = []
        for i, (text, s, b) in enumerate(lines):
            para = OxmlElement('w:p')
            pPr = OxmlElement('w:pPr')
            # Center
            jc = OxmlElement('w:jc')
            jc.set(qn('w:val'), 'center')
            pPr.append(jc)
            # Spacing
            spacing = OxmlElement('w:spacing')
            spacing.set(qn('w:before'), '40')
            spacing.set(qn('w:after'), '40')
            pPr.append(spacing)
            # Border (top only on first, bottom only on last, left+right on all)
            pBdr = OxmlElement('w:pBdr')
            for side in ['left', 'right']:
                bdr = OxmlElement(f'w:{side}')
                bdr.set(qn('w:val'), 'single')
                bdr.set(qn('w:sz'), str(border_sz))
                bdr.set(qn('w:space'), '8')
                bdr.set(qn('w:color'), '000000')
                pBdr.append(bdr)
            if i == 0:  # first line gets top border
                bdr = OxmlElement('w:top')
                bdr.set(qn('w:val'), 'single')
                bdr.set(qn('w:sz'), str(border_sz))
                bdr.set(qn('w:space'), '8')
                bdr.set(qn('w:color'), '000000')
                pBdr.append(bdr)
            if i == len(lines) - 1:  # last line gets bottom border
                bdr = OxmlElement('w:bottom')
                bdr.set(qn('w:val'), 'single')
                bdr.set(qn('w:sz'), str(border_sz))
                bdr.set(qn('w:space'), '8')
                bdr.set(qn('w:color'), '000000')
                pBdr.append(bdr)
            pPr.append(pBdr)
            para.append(pPr)
            # Run
            if text:
                r = OxmlElement('w:r')
                rPr = OxmlElement('w:rPr')
                rFonts = OxmlElement('w:rFonts')
                rFonts.set(qn('w:ascii'), 'Times New Roman')
                rFonts.set(qn('w:hAnsi'), 'Times New Roman')
                rPr.append(rFonts)
                sz_ = OxmlElement('w:sz')
                sz_.set(qn('w:val'), str(int(s * 2)))
                rPr.append(sz_)
                if b:
                    rPr.append(OxmlElement('w:b'))
                r.append(rPr)
                t = OxmlElement('w:t')
                t.set('{http://www.w3.org/XML/1998/namespace}space', 'preserve')
                t.text = text
                r.append(t)
                para.append(r)
            paras.append(para)
        return paras

    # Insertion position (avant le premier enfant du body)
    insert_before = body[0]

    elements = []

    # Espace supérieur
    elements.append(new_para('', before=0, after=120))

    # LOGOS placeholder (text symbolique)
    elements.append(new_para('[Drapeau du Sénégal]    [Logo UADB]',
        size=10, italic=True, before=0, after=80, color='888888'))

    # REPUBLIQUE DU SENEGAL
    elements.append(new_para('REPUBLIQUE DU SENEGAL',
        size=13, bold=True, before=40, after=40))

    # Ministère (sans ligne de séparation)
    elements.append(new_para(
        "Ministere de l'Enseignement superieur, de la Recherche et de l'Innovation",
        size=11, before=0, after=120))

    # Université (plus grand, sans ligne de séparation)
    elements.append(new_para('Universite Alioune Diop de Bambey',
        size=14, bold=True, before=0, after=40))

    # UFR
    elements.append(new_para(
        'UFR Sciences Appliquees et Technologies de l\'Information et de la Communication (SATIC)',
        size=11, before=0, after=40))

    # Master 2 (sans tirets longs ni lignes)
    elements.append(new_para(
        'Master 2 Informatique, specialite Securite des Systemes d\'Information',
        size=11, before=0, after=120))

    # Module
    elements.append(new_para('Module : Management de la Securite Informatique',
        size=12, bold=False, before=0, after=120))

    # Encadré titre (avec bordure mais sans lignes de séparation)
    title_lines = [
        ('TRAVAUX PRATIQUES', 10, False),
        ('', 6, False),
        ('Dossier integratif : Diagnostic, Analyse des risques,', 14, True),
        ('Gouvernance et Continuite d\'activite', 14, True),
        ('', 6, False),
        ('EduConnect Senegal', 13, False),
    ]
    for p in new_para_box(title_lines, border_sz=8):
        elements.append(p)

    # Espace
    elements.append(new_para('', before=0, after=160))

    # Section auteurs / encadrant (deux colonnes via texte avec tabulation)
    def new_authors_para():
        """Paragraphe avec "Presente par" à gauche et "Encadre par" à droite via tabs."""
        para = OxmlElement('w:p')
        pPr = OxmlElement('w:pPr')
        spacing = OxmlElement('w:spacing')
        spacing.set(qn('w:before'), '0')
        spacing.set(qn('w:after'), '40')
        pPr.append(spacing)
        # Tab stop à 9cm pour "Encadré par"
        tabs = OxmlElement('w:tabs')
        tab = OxmlElement('w:tab')
        tab.set(qn('w:val'), 'left')
        tab.set(qn('w:pos'), str(int(9 * 567)))  # 9cm en twips
        tabs.append(tab)
        pPr.append(tabs)
        para.append(pPr)
        return para

    def add_run_to_p(para, text, size=12, bold=False, underline=False, tab=False):
        r = OxmlElement('w:r')
        rPr = OxmlElement('w:rPr')
        rFonts = OxmlElement('w:rFonts')
        rFonts.set(qn('w:ascii'), 'Times New Roman')
        rFonts.set(qn('w:hAnsi'), 'Times New Roman')
        rPr.append(rFonts)
        sz_ = OxmlElement('w:sz')
        sz_.set(qn('w:val'), str(int(size * 2)))
        rPr.append(sz_)
        if bold:
            rPr.append(OxmlElement('w:b'))
        if underline:
            u = OxmlElement('w:u')
            u.set(qn('w:val'), 'single')
            rPr.append(u)
        r.append(rPr)
        if tab:
            t = OxmlElement('w:tab')
            r.append(t)
        else:
            t = OxmlElement('w:t')
            t.set('{http://www.w3.org/XML/1998/namespace}space', 'preserve')
            t.text = text
            r.append(t)
        para.append(r)

    # Ligne "Presente par :"    "Encadre par :"
    p1 = new_authors_para()
    add_run_to_p(p1, 'Presente par :', size=12, bold=False, underline=True)
    add_run_to_p(p1, '', tab=True)
    add_run_to_p(p1, 'Encadre par :', size=12, bold=False, underline=True)
    elements.append(p1)

    # Ligne "Boubacar NIANG"    "Dr. Babacar MBAYE"
    p2 = new_authors_para()
    add_run_to_p(p2, 'Boubacar NIANG', size=12)
    add_run_to_p(p2, '', tab=True)
    add_run_to_p(p2, 'Dr. Babacar MBAYE', size=12)
    elements.append(p2)

    # Ligne "Serigne Saliou GAYE"
    p3 = new_authors_para()
    add_run_to_p(p3, 'Serigne Saliou GAYE', size=12)
    elements.append(p3)

    # Espace
    elements.append(new_para('', before=0, after=160))

    # Année académique (sans tiret long)
    elements.append(new_para('Annee academique 2026 / 2027',
        size=12, bold=False, before=0, after=80))

    # Saut de page
    page_break_para = OxmlElement('w:p')
    pb_pPr = OxmlElement('w:pPr')
    pb_spacing = OxmlElement('w:spacing')
    pb_spacing.set(qn('w:before'), '0')
    pb_spacing.set(qn('w:after'), '0')
    pb_pPr.append(pb_spacing)
    page_break_para.append(pb_pPr)
    pb_r = OxmlElement('w:r')
    pb_br = OxmlElement('w:br')
    pb_br.set(qn('w:type'), 'page')
    pb_r.append(pb_br)
    page_break_para.append(pb_r)
    elements.append(page_break_para)

    # Insérer tous les éléments avant le premier enfant du body
    for elem in reversed(elements):
        body.insert(0, elem)


def main():
    doc = Document(INPUT)

    # Supprimer l'ancienne page de garde
    clear_first_page(doc)

    # Ajouter la bordure de page (section 0)
    set_page_border(doc)

    # Construire et insérer la nouvelle page de garde
    build_cover_page(doc)

    doc.save(OUTPUT)
    print(f'Document sauvegarde : {OUTPUT}')

    # Verification
    doc2 = Document(OUTPUT)
    # Afficher les 20 premiers paragraphes
    for i, p in enumerate(doc2.paragraphs[:20]):
        if p.text.strip():
            print(f'  [{i}] {p.text[:80]}')


if __name__ == '__main__':
    main()
