import json
import os
from pathlib import Path
import streamlit as st
from modules.common import DATA, modules_data

def render():
    st.title("Administration pédagogique")
    # En local, ne consulter Streamlit Secrets que si le fichier est présent.
    # Sur Streamlit Cloud, secrets.toml est fourni par la plateforme.
    expected=os.environ.get("ADMIN_PASSWORD","")
    secret_file=Path(__file__).resolve().parents[1]/".streamlit"/"secrets.toml"
    if secret_file.exists():
        try: expected=st.secrets.get("ADMIN_PASSWORD",expected)
        except Exception: pass
    elif os.environ.get("STREAMLIT_SHARING_MODE") or os.environ.get("HOSTED"): # mode hébergé, selon la plateforme
        try: expected=st.secrets.get("ADMIN_PASSWORD",expected)
        except Exception: pass
    if not expected:
        st.warning("Définissez ADMIN_PASSWORD dans .streamlit/secrets.toml ou dans les secrets Streamlit Cloud pour activer l'administration.")
        st.code('ADMIN_PASSWORD = "votre-mot-de-passe"',language="toml"); return
    password=st.text_input("Mot de passe administrateur",type="password")
    if password!=expected: st.info("Connectez-vous avec le mot de passe configuré."); return
    data=modules_data(); modules=[x['module'] for x in data]
    selected=st.selectbox("Module",modules)
    with st.form("add_lesson"):
        name=st.text_input("Titre du cours"); body=st.text_area("Explication"); example=st.text_area("Exemple pratique")
        submitted=st.form_submit_button("Ajouter le cours")
    if submitted:
        if not all(x.strip() for x in [name,body,example]): st.error("Les trois champs sont obligatoires.")
        elif any(x[0].casefold()==name.strip().casefold() for m in data if m['module']==selected for x in m['cours']): st.error("Ce titre existe déjà dans ce module.")
        else:
            for m in data:
                if m['module']==selected: m['cours'].append([name.strip(),body.strip(),example.strip()])
            DATA.write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding="utf-8"); st.success("Cours ajouté."); st.rerun()
    st.divider(); st.subheader("Modifier un cours")
    m=next(x for x in data if x['module']==selected)
    course=st.selectbox("Cours à modifier",[x[0] for x in m['cours']])
    old=next(x for x in m['cours'] if x[0]==course)
    with st.form("edit_lesson"):
        edit_title=st.text_input("Titre",value=old[0]); edit_body=st.text_area("Explication",value=old[1]); edit_example=st.text_area("Exemple",value=old[2])
        save_lesson=st.form_submit_button("Enregistrer les modifications")
    if save_lesson:
        if not all(x.strip() for x in [edit_title,edit_body,edit_example]): st.error("Les champs sont obligatoires.")
        else:
            for lesson in m['cours']:
                if lesson[0]==course: lesson[:]=[edit_title.strip(),edit_body.strip(),edit_example.strip()]
            DATA.write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding="utf-8"); st.success("Cours modifié."); st.rerun()
    st.subheader("Supprimer un cours")
    course=st.selectbox("Cours à supprimer",[x[0] for x in m['cours']],key="remove_lesson")
    if st.button("Supprimer le cours sélectionné"):
        m['cours']=[x for x in m['cours'] if x[0]!=course]; DATA.write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding="utf-8"); st.success("Cours supprimé."); st.rerun()
    st.caption("Les contenus sont enregistrés dans les fichiers JSON du dossier data/.")
    st.divider(); st.subheader("Gestion des quiz")
    quiz_path=DATA.with_name("quiz.json")
    quiz_data=json.loads(quiz_path.read_text(encoding="utf-8"))
    with st.form("add_quiz"):
        question=st.text_input("Nouvelle question")
        options=[st.text_input(f"Choix {i+1}",key=f"admin_opt_{i}") for i in range(3)]
        answer=st.selectbox("Bonne réponse",[0,1,2],format_func=lambda i:f"Choix {i+1}")
        explanation=st.text_area("Explication")
        add=st.form_submit_button("Ajouter la question")
    if add:
        if not question.strip() or not explanation.strip() or any(not o.strip() for o in options): st.error("Complétez la question, les choix et l'explication.")
        else:
            quiz_data.append({"question":question.strip(),"options":options,"answer":answer,"explanation":explanation.strip()})
            quiz_path.write_text(json.dumps(quiz_data,ensure_ascii=False,indent=2),encoding="utf-8"); st.success("Question ajoutée."); st.rerun()
    if quiz_data:
        st.subheader("Modifier une question")
        edit_question=st.selectbox("Question à modifier",[x['question'] for x in quiz_data],key="admin_edit_quiz")
        oldq=next(x for x in quiz_data if x['question']==edit_question)
        with st.form("edit_quiz"):
            qtext=st.text_input("Question",value=oldq['question'])
            qoptions=[st.text_input(f"Choix {i+1}",value=oldq['options'][i],key=f"edit_opt_{i}") for i in range(3)]
            qanswer=st.selectbox("Bonne réponse",[0,1,2],index=oldq['answer'],format_func=lambda i:f"Choix {i+1}")
            qexplanation=st.text_area("Explication",value=oldq['explanation'])
            save_quiz=st.form_submit_button("Enregistrer la question")
        if save_quiz:
            if not qtext.strip() or not qexplanation.strip() or any(not x.strip() for x in qoptions): st.error("Tous les champs sont obligatoires.")
            else:
                oldq.update({"question":qtext.strip(),"options":qoptions,"answer":qanswer,"explanation":qexplanation.strip()})
                quiz_path.write_text(json.dumps(quiz_data,ensure_ascii=False,indent=2),encoding="utf-8"); st.success("Question modifiée."); st.rerun()
        remove=st.selectbox("Question à supprimer",[x['question'] for x in quiz_data],key="admin_remove_quiz")
        if st.button("Supprimer cette question"):
            quiz_data=[x for x in quiz_data if x['question']!=remove]
            quiz_path.write_text(json.dumps(quiz_data,ensure_ascii=False,indent=2),encoding="utf-8"); st.success("Question supprimée."); st.rerun()
    st.divider(); st.subheader("Gestion des cas pratiques")
    exercise_path=DATA.with_name("exercices.json")
    exercises=json.loads(exercise_path.read_text(encoding="utf-8"))
    with st.form("add_exercise"):
        title=st.text_input("Titre du cas")
        prompt=st.text_area("Énoncé")
        solution=st.text_area("Correction détaillée")
        add_exercise=st.form_submit_button("Ajouter le cas")
    if add_exercise:
        if not all(x.strip() for x in [title,prompt,solution]): st.error("Tous les champs sont obligatoires.")
        else:
            exercises.append({"title":title.strip(),"question":prompt.strip(),"answer":solution.strip()})
            exercise_path.write_text(json.dumps(exercises,ensure_ascii=False,indent=2),encoding="utf-8"); st.success("Cas ajouté."); st.rerun()
    if exercises:
        st.subheader("Modifier un cas pratique")
        edit_exercise=st.selectbox("Cas à modifier",[x['title'] for x in exercises],key="admin_edit_exercise")
        olde=next(x for x in exercises if x['title']==edit_exercise)
        with st.form("edit_exercise"):
            etitle=st.text_input("Titre du cas",value=olde['title']); eprompt=st.text_area("Énoncé",value=olde['question']); esolution=st.text_area("Correction",value=olde['answer'])
            save_exercise=st.form_submit_button("Enregistrer le cas")
        if save_exercise:
            if not all(x.strip() for x in [etitle,eprompt,esolution]): st.error("Tous les champs sont obligatoires.")
            else:
                olde.update({"title":etitle.strip(),"question":eprompt.strip(),"answer":esolution.strip()})
                exercise_path.write_text(json.dumps(exercises,ensure_ascii=False,indent=2),encoding="utf-8"); st.success("Cas modifié."); st.rerun()
        remove_exercise=st.selectbox("Cas à supprimer",[x['title'] for x in exercises],key="admin_remove_exercise")
        if st.button("Supprimer ce cas"):
            exercises=[x for x in exercises if x['title']!=remove_exercise]
            exercise_path.write_text(json.dumps(exercises,ensure_ascii=False,indent=2),encoding="utf-8"); st.success("Cas supprimé."); st.rerun()
    st.divider(); st.subheader("Importer un fichier de valeurs de démonstration")
    st.caption("Colonnes requises : symbole, nom, secteur, prix_fcfa, variation_pct, dividende_fcfa. L'import remplace le fichier local; n'importez que des données que vous pouvez qualifier correctement.")
    uploaded=st.file_uploader("CSV ou Excel (.xlsx)",type=["csv","xlsx"],key="demo_upload")
    if uploaded is not None:
        try:
            import pandas as pd
            incoming=pd.read_csv(uploaded) if uploaded.name.lower().endswith(".csv") else pd.read_excel(uploaded)
            required={"symbole","nom","secteur","prix_fcfa","variation_pct","dividende_fcfa"}
            missing=required-set(incoming.columns)
            if missing: st.error("Colonnes absentes : "+", ".join(sorted(missing)))
            elif incoming.empty or incoming[list(required)].isna().any().any(): st.error("Le fichier doit contenir des lignes complètes.")
            elif (pd.to_numeric(incoming["prix_fcfa"],errors="coerce")<=0).any(): st.error("Chaque prix doit être un nombre positif.")
            else:
                st.dataframe(incoming,use_container_width=True,hide_index=True)
                if st.button("Remplacer les valeurs DEMO locales"):
                    incoming[list(required)].to_csv(DATA.with_name("societes.csv"),index=False,encoding="utf-8")
                    st.success("Fichier de démonstration remplacé."); st.rerun()
        except Exception as exc: st.error(f"Lecture impossible : {exc}")
