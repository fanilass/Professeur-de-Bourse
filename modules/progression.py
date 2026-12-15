import streamlit as st
from modules.common import modules_data
from utils.database import completed

def render(username):
    st.title("Ma progression")
    done=completed(username); data=modules_data(); total=sum(len(m['cours']) for m in data)
    st.progress(len(done)/max(1,total),text=f"{len(done)} cours terminés sur {total}")
    for m in data:
        count=sum((m['module'],x[0]) in done for x in m['cours'])
        st.write(f"**{m['module']}** — {count}/{len(m['cours'])}")
        st.progress(count/max(1,len(m['cours'])))
    if 'quiz_score' in st.session_state: st.metric("Dernier score au quiz",f"{st.session_state.quiz_score}/100")
    st.caption("La progression est enregistrée localement dans SQLite sur cette instance de l'application.")
