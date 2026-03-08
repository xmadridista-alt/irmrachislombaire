import streamlit as st

# Configuration de la page
st.set_page_config(page_title="SmartRadiology - IRM Lombaire", layout="wide")

# --- EN-TÊTE PROFESSIONNEL ---
st.title("SmartRadiology - Rachis Lombaire")

with st.container():
    st.info(
        """
        **Bienvenue sur SmartRadiology** Développé par le **Dr Kabaou Nadim**, Médecin Radiologue.
        """
    )

st.markdown("---")

# --- 1. FONCTION POUR LES GÉNÉRALITÉS ---
def generer_generalites():
    st.subheader("1. Indication & Technique")
    c1, c2 = st.columns(2)
    with c1:
        indication = st.text_input("Indication :", value="Lombosciatalgie.")
    with c2:
        technique = st.text_area("Technique :", value="Exploration du rachis lombaire par des séquences axiales T2, sagittales T1 et T2.", height=68)
    
    st.markdown("---")
    st.subheader("2. Résultats Généraux")
    
    phrases_gen = []
    
    # Col 1 : Canal & Cône
    c1, c2 = st.columns(2)
    with c1:
        st.markdown("**Canal & Cône**")
        canal_opt = st.selectbox("Canal Lombaire", ["dimensions normales", "constitutionnellement limites", "constitutionnellement étroite"])
        phrases_gen.append(f"Canal lombaire de {canal_opt}.")
        
        cone_mode = st.radio("Cône Terminal", ["Normal (L1)", "T12", "T12-L1", "Terminaison basse"], horizontal=True)
        if cone_mode == "Terminaison basse":
            niv_bas = st.text_input("Préciser niveau (ex: L2)", value="L2")
            phrases_gen.append(f"Terminaison basse du cône terminal en regard de {niv_bas}.")
        elif cone_mode == "Normal (L1)":
            phrases_gen.append("Projection normale du cône terminal en projection de L1.")
        else:
            phrases_gen.append(f"Projection normale du cône terminal en projection de {cone_mode}.")

    # Col 2 : Statique, Signal, Muscles
    with c2:
        st.markdown("**Statique & Os**")
        statique = st.radio("Statique Rachidienne", ["Normale", "Scoliose Droite", "Scoliose Gauche"], horizontal=True)
        if statique == "Normale":
            phrases_gen.append("Pas d’anomalie de la statique rachidienne.")
        elif statique == "Scoliose Droite":
            phrases_gen.append("Scoliose à convexité droite.")
        else:
            phrases_gen.append("Scoliose à convexité gauche.")

        phrases_gen.append("Absence de signal osseux péjoratif.")
        
        has_hemangiome = st.checkbox("Hémangiome ?")
        if has_hemangiome:
            locs = st.multiselect("Localisation Hémangiome", ["T12", "L1", "L2", "L3", "L4", "L5"])
            if locs:
                loc_str = ", ".join(locs)
                phrases_gen.append(f"Hémangiome quiescent du corps vertébral de {loc_str}.")
            else:
                phrases_gen.append("Hémangiome quiescent (niveau non précisé).")

        muscles_deg = st.checkbox("Dégénérescence Graisseuse ?")
        if muscles_deg:
            grade_m = st.selectbox("Grade Muscles", ["1", "2", "3", "4"])
            phrases_gen.append(f"Dégénérescence graisseuse des muscles para vertébraux de grade {grade_m}.")
        else:
            phrases_gen.append("Trophicité normale des muscles érecteurs du rachis.")

    return indication, technique, phrases_gen


# --- 2. FONCTION POUR LES ÉTAGES ---
def generer_etage(label, racine_a, racine_b):
    st.markdown(f"### * Étage {label}")
    st.markdown("---")
    phrases = []
    
    # --- Structurel ---
    col_struct1, col_struct2 = st.columns(2)
    with col_struct1:
        is_spondylo = st.checkbox("Spondylolisthésis ?", key=f"spondylo_{label}")
        if is_spondylo:
            c_grade, c_lyse = st.columns(2)
            grade_spondylo = c_grade.selectbox("Grade", ["1", "2", "3"], key=f"spondylo_gr_{label}")
            lyse_isthmique = c_lyse.checkbox("Avec Lyse Isthmique ?", key=f"lyse_{label}")
            txt_lyse = "par lyse isthmique" if lyse_isthmique else "sans lyse isthmique évidente"
            phrases.append(f"Spondylolisthésis de grade {grade_spondylo} {txt_lyse}.")

        is_pincement = st.checkbox("Pincement discal ?", key=f"pincement_{label}")
        if is_pincement:
            phrases.append("Pincement discal.")

    with col_struct2:
        is_deshydratation = st.checkbox("Déshydratation discale ?", key=f"deshydr_{label}")
        if is_deshydratation:
            grade_pfirrmann = st.selectbox("Grade Pfirrmann", ["1", "2", "3", "4", "5"], key=f"pfirrm_{label}")
            phrases.append(f"Déshydratation discale grade {grade_pfirrmann}.")

        is_modic = st.checkbox("Remaniements Modic ?", key=f"modic_{label}")
        if is_modic:
            type_modic = st.selectbox("Type Modic", ["1", "2", "3"], key=f"type_modic_{label}")
            phrases.append(f"Remaniements dégénératifs Modic {type_modic} des plateaux vertébraux.")

    # --- Pathologie Discale ---
    st.write("#### Disque & Conflits")
    options_disque = [
        "Normal (Absence de bombement)",
        "Discopathie protrusive sans saillie focale",
        "Protrusion Latéralisée (Conflit possible)",
        "Sténose Canalaire Centrale (Schizas)",
        "Hernie Discale"
    ]
    choix_disque = st.radio(f"Pathologie Discale ({label}) :", options_disque, key=f"disque_{label}", label_visibility="collapsed")

    masquer_reste = False

    if choix_disque == "Normal (Absence de bombement)":
        phrases.append("Absence de bombement discal.")

    elif choix_disque == "Discopathie protrusive sans saillie focale":
        phrases.append("Discopathie protrusive sans saillie focale.")

    elif choix_disque == "Protrusion Latéralisée (Conflit possible)":
        c1, c2, c3 = st.columns(3)
        cote = c1.selectbox("Côté", ["droite", "gauche"], key=f"prot_cote_{label}")
        conflit = c2.radio("Conflit ?", ["Non conflictuelle", "Conflictuelle"], key=f"prot_conf_{label}")
        
        if conflit == "Conflictuelle":
            racine_choisie = c3.selectbox("Racine ?", [f"la racine {racine_a}", f"l'émergence de la racine {racine_b}"], key=f"prot_rac_{label}")
            phrases.append(f"Discopathie protrusive latéralisée à {cote}, arrivant en contact avec {racine_choisie}.")
        else:
            # ICI : On ne cite plus la racine
            phrases.append(f"Discopathie protrusive latéralisée à {cote} sans conflit disco-radiculaire évident.")
            
    elif choix_disque == "Sténose Canalaire Centrale (Schizas)":
        masquer_reste = True
        grade = st.selectbox("Grade Schizas", ["B", "C", "D"], key=f"schizas_{label}")
        phrases.append(f"Discopathie protrusive associée à une arthrose inter apophysaire postérieure et une hypertrophie du ligament jaune.")
        phrases.append(f"L’ensemble est responsable d’une sténose canalaire centrale Schizas « {grade} ».")
        
    elif choix_disque == "Hernie Discale":
        c1, c2, c3, c4 = st.columns(4)
        type_h = c1.selectbox("Type", ["médiane", "paramédiane", "foraminale", "post-foraminale"], key=f"hern_type_{label}")
        
        cote_h = ""
        if type_h != "médiane":
            cote_h = c2.selectbox("Côté", ["droite", "gauche"], key=f"hern_cote_{label}")
        else:
            c2.write("*(Médiane)*")

        allure_h = c3.radio("Allure", ["conflictuelle", "non conflictuelle"], key=f"hern_allure_{label}")
        
        txt_cote = f" {cote_h}" if cote_h else ""
        
        # LOGIQUE CORRIGÉE : On ne calcule la racine que si conflictuelle
        if allure_h == "conflictuelle":
            # Calcul automatique de la racine touchée
            racine_conflit_txt = f"l'émergence de la racine {racine_b}" if type_h in ["médiane", "paramédiane"] else f"la racine {racine_a}"
            phrases.append(f"Discopathie protrusive avec hernie {type_h}{txt_cote}, d’allure conflictuelle avec {racine_conflit_txt}.")
        else:
            # Pas de conflit -> Pas de racine citée
            phrases.append(f"Discopathie protrusive avec hernie {type_h}{txt_cote}, sans conflit disco-radiculaire évident.")

    # --- Foramens / Arthrose / Ligament ---
    if not masquer_reste:
        col_f, col_a, col_l = st.columns(3)
        with col_f:
            st.markdown("**Foramens**")
            choix_foramen = st.selectbox("", ["Libres", "Rétrécissement modéré", "Sténose serrée"], key=f"foram_{label}")
            if choix_foramen == "Libres":
                phrases.append("Foramens libres.")
            else:
                cote_f = st.radio("Côté", ["droit", "gauche", "bilatéral"], key=f"foram_side_{label}")
                if choix_foramen == "Rétrécissement modéré":
                    phrases.append(f"Rétrécissement foraminal modéré {cote_f}.")
                else:
                    phrases.append(f"Sténose foraminale {cote_f}.")
        with col_a:
            st.markdown("**Arthrose Post.**")
            choix_arthrose = st.selectbox("", ["Absence", "Arthrose simple", "Avec hypertrophie massif"], key=f"arth_{label}")
            if choix_arthrose == "Absence":
                phrases.append("Absence d’arthrose inter apophysaire postérieure.")
            elif choix_arthrose == "Arthrose simple":
                sev = st.radio("Sévérité", ["débutante", "modérée", "sévère"], key=f"arth_sev_{label}")
                phrases.append(f"Arthrose interapophysaire {sev}.")
            elif choix_arthrose == "Avec hypertrophie massif":
                phrases.append("Arthrose interapophysaire postérieure avec hypertrophie du massif articulaire.")
        with col_l:
            st.markdown("**Ligament Jaune**")
            ligament = st.checkbox("Hypertrophie ?", key=f"lig_{label}")
            if ligament:
                phrases.append("Hypertrophie du ligament jaune.")
            else:
                phrases.append("Absence d’hypertrophie du ligament jaune.")

    texte_etage = f"* Étage {label} :\n"
    for p in phrases:
        texte_etage += f"  - {p}\n"
    return texte_etage


# --- 3. INTERFACE PRINCIPALE ---
col_input, col_output = st.columns([1.3, 1])

# --- COLONNE GAUCHE : SAISIE ---
with col_input:
    # A. Généralités
    val_indic, val_tech, phrases_generales = generer_generalites()
    
    st.markdown("---")
    st.subheader("3. Étages Lombaires")

    # B. Étages Optionnels
    with st.expander("Étages Optionnels (L1-L2, L2-L3)"):
        active_l1 = st.checkbox("L1-L2")
        active_l2 = st.checkbox("L2-L3")

    # C. Construction des blocs de texte pour les étages
    blocs_etages = []
    if active_l1:
        blocs_etages.append(generer_etage("L1-L2", "L1", "L2"))
    if active_l2:
        blocs_etages.append(generer_etage("L2-L3", "L2", "L3"))

    # D. Étages Standards
    blocs_etages.append(generer_etage("L3-L4", "L3", "L4"))
    blocs_etages.append(generer_etage("L4-L5", "L4", "L5"))
    blocs_etages.append(generer_etage("L5-S1", "L5", "S1"))


# --- CONSTRUCTION DU TEXTE FINAL ---
text_final = f"INDICATION :\n{val_indic}\n\n"
text_final += f"TECHNIQUE :\n{val_tech}\n\n"
text_final += "RESULTATS :\n"
# Généralités (Puces)
for p in phrases_generales:
    text_final += f"  - {p}\n"
text_final += "\n"
# Étages
text_final += "\n".join(blocs_etages)

text_final += "\nCONCLUSION :\nBilan d'une lombosciatalgie."


# --- COLONNE DROITE : RESULTAT ---
with col_output:
    st.subheader("Compte Rendu Final")
    
    # Zone d'édition
    st.text_area("Zone d'édition (Modifiable)", value=text_final, height=600)
    
    st.success("👇 Bouton Copier ci-dessous (au survol du cadre noir)")
    st.code(text_final, language=None)