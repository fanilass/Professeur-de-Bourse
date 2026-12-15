"""Les supports et fiches PDF sont servis depuis les modules concernés."""
import streamlit as st
from modules.common import modules_data
from utils.pdf_generator import glossary_pdf
def render():
    st.title("Fiches et supports de révision")
    st.write("Téléchargez le glossaire ou révisez les synthèses courtes des modules.")
    for module in modules_data():
        with st.expander(module['module']):
            for title,body,example in module['cours']:
                st.markdown(f"**{title}** — {body}")
                st.caption("Exemple : "+example)
    glossary=next((m for m in modules_data() if m['module'].startswith('3 ·')),None)
    terms=[(x[0],x[1]+" Exemple : "+x[2]) for x in glossary['cours']]
    st.download_button("Télécharger le glossaire PDF",glossary_pdf(terms),"glossaire_boursier.pdf","application/pdf")
