"""Application éducative Streamlit : Mon professeur de bourse."""
from pathlib import Path
import sys

# Streamlit Cloud peut lancer l'application avec un répertoire de travail
# différent de la racine du dépôt. Ajoute explicitement la racine du projet
# pour que les paquets locaux `modules` et `utils` soient résolus.
PROJECT_ROOT = Path(__file__).resolve().parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import streamlit as st
import pandas as pd
from config import APP_TITLE, APP_SUBTITLE, DEMO_NOTICE
from modules.common import modules_data, render_module
from modules.accueil import render as home
from modules.professeur import render as teacher
from modules.quiz import render as quiz
from modules.cas_pratiques import render as cases
from modules.progression import render as progress
from modules.supports import render as materials
from modules.administration import render as admin
from utils.mobile_install import render_mobile_install

st.set_page_config(page_title=APP_TITLE,page_icon="📈",layout="wide",initial_sidebar_state="expanded")
st.markdown("""<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@600;700;800&display=swap');
:root{--ink:#13283e;--blue:#124b78;--green:#168457;--paper:#f5f8fb}
html,body,[class*="css"]{font-family:'DM Sans',sans-serif}
.stApp{background:var(--paper)} h1,h2,h3{font-family:'Manrope',sans-serif;color:var(--ink)}
[data-testid="stMetric"]{background:white;border:1px solid #e5ebf1;padding:16px;border-radius:16px}
div[data-testid="stExpander"]{background:white;border-radius:14px;border:1px solid #e5ebf1}
div.stButton>button{border-radius:11px;font-weight:600}
section[data-testid="stSidebar"]{background:#eef3f8}
@media(max-width:768px){
  .block-container{padding:1rem 1rem 2rem;max-width:100%}
  [data-testid="stHorizontalBlock"]{gap:.65rem}
  [data-testid="stMetric"]{padding:12px;border-radius:12px}
  h1{font-size:1.65rem!important} h2{font-size:1.35rem!important}
  div.stButton>button{min-height:2.8rem}
}
</style>""",unsafe_allow_html=True)

if "page" not in st.session_state: st.session_state.page="Accueil"
if "username" not in st.session_state: st.session_state.username="Apprenant"

with st.sidebar:
    st.markdown("# 📈 Professeur de bourse")
    st.caption("BRVM · Apprendre à son rythme")
    render_mobile_install()
    name=st.text_input("Votre prénom / pseudo",value=st.session_state.username,key="name_input")
    if name.strip(): st.session_state.username=name.strip()[:40]
    st.divider()
    query=st.text_input("🔎 Rechercher un cours",placeholder="Dividende, action…",key="course_search")
    courses=modules_data()
    search_results=[]
    if query.strip():
        search_results=[(m,l) for m in courses for l in m['cours'] if query.casefold() in (m['module']+" "+l[0]+" "+l[1]).casefold()]
        for m,l in search_results[:8]:
            if st.button(f"{l[0]} · {m['module'].split(' ·')[0]}",key=f"search_{m['module']}_{l[0]}"):
                st.session_state.page=m['module']; st.session_state.last_course=l[0]; st.rerun()
        if not search_results: st.caption("Aucun résultat.")
    st.markdown("### Parcours")
    if st.button("🏠 Accueil",use_container_width=True): st.session_state.page="Accueil"
    for m in courses:
        if st.button(m['module'],use_container_width=True): st.session_state.page=m['module']
    favorites=sorted(st.session_state.get("favorites",set()))
    if favorites:
        st.caption("Favoris")
        for module,title in favorites:
            if st.button("★ "+title,key=f"sidefav_{module}_{title}",use_container_width=True): st.session_state.page=module; st.rerun()
    st.divider()
    for label in ["💬 Professeur","🧩 Quiz de révision","📝 Cas pratiques","📚 Fiches de révision","📊 Ma progression","🔧 Administration"]:
        if st.button(label,use_container_width=True): st.session_state.page=label
    dark=st.toggle("Mode sombre",value=st.session_state.get("dark",False),key="dark_toggle")
    st.session_state.dark=dark
    if dark: st.markdown("<style>.stApp{background:#101923;color:#edf4fb}h1,h2,h3{color:#edf4fb}[data-testid='stMetric'],div[data-testid='stExpander']{background:#1b2a38;border-color:#33475a}section[data-testid='stSidebar']{background:#182633}</style>",unsafe_allow_html=True)

page=st.session_state.page
if page=="Accueil": home(st.session_state.username)
elif page=="💬 Professeur": teacher()
elif page=="🧩 Quiz de révision": quiz()
elif page=="📝 Cas pratiques": cases()
elif page=="📚 Fiches de révision": materials()
elif page=="📊 Ma progression": progress(st.session_state.username)
elif page=="🔧 Administration": admin()
else: render_module(page,st.session_state.username)

with st.sidebar:
    st.divider(); st.caption("À visée éducative; pas un conseil financier.")
    st.caption("Cours et prix fictifs explicitement signalés. Consultez les sources officielles pour les données et règles à jour.")
