from pathlib import Path

from modules.common import modules_data
import streamlit as st
from utils.database import completed
from config import DEMO_NOTICE

def render(username):
    data=modules_data(); done=completed(username); all_lessons=sum(len(x['cours']) for x in data); total_done=len(done)
    logo_col, title_col = st.columns([1, 3], vertical_alignment="center")
    with logo_col:
        project_root = Path(__file__).resolve().parent.parent
        logo_paths = (project_root / "static" / "Logo_BRVM.jpg", project_root / "Logo_BRVM.jpg")
        logo_path = next((path for path in logo_paths if path.is_file()), None)
        if logo_path:
            st.image(str(logo_path), width=230)
    with title_col:
        st.title("Bienvenue dans votre salle de cours")
        st.markdown("### MON PROFESSEUR DE BOURSE\nComprendre, apprendre et investir à la BRVM")
    st.write("Un parcours progressif, en français simple, pour comprendre les marchés financiers et apprendre à raisonner avec prudence.")
    st.info(DEMO_NOTICE)
    a,b,c=st.columns(3); a.metric("Progression",f"{total_done/max(1,all_lessons):.0%}"); b.metric("Cours terminés",f"{total_done}/{all_lessons}"); c.metric("Modules",len(data))
    st.progress(total_done/max(1,all_lessons))
    st.caption("Dernier cours consulté : "+st.session_state.get("last_course","Pas encore de cours consulté"))
    favorites=sorted(st.session_state.get("favorites",set()))
    if favorites:
        st.subheader("Vos favoris")
        for module,title in favorites:
            st.markdown(f"★ **{title}** — {module}")
    st.subheader("Votre parcours")
    for i in range(0,len(data),3):
        cols=st.columns(3)
        for col,m in zip(cols,data[i:i+3]):
            with col.container(border=True):
                st.markdown(f"**{m['module']}**")
                st.caption(f"{sum((m['module'],x[0]) in done for x in m['cours'])}/{len(m['cours'])} cours terminés")
                if st.button("Ouvrir le module",key=f"home_{m['module']}"):
                    st.session_state.page=m['module']; st.rerun()
    x,y=st.columns(2)
    if x.button("▶ Commencer mon apprentissage",type="primary",use_container_width=True): st.session_state.page=data[0]['module']; st.rerun()
    if y.button("🎯 Faire le quiz",use_container_width=True): st.session_state.page="Quiz de révision"; st.rerun()
    st.subheader("Accès rapide")
    p,q=st.columns(2)
    if p.button("🧮 Calculatrices",use_container_width=True): st.session_state.page="4 · Actions et dividendes"; st.rerun()
    if q.button("📈 Simulateur virtuel",use_container_width=True): st.session_state.page="10 · Simulateur de bourse"; st.rerun()
