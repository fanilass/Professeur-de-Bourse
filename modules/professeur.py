import streamlit as st
from modules.common import modules_data

def render():
    st.title("💬 Pose ta question au professeur")
    st.write("Mode pédagogique local : les réponses s'appuient sur les leçons intégrées. Aucune API externe ni donnée de marché en direct n'est utilisée.")
    level=st.selectbox("Niveau d'explication",["Débutant","Intermédiaire","Avancé"])
    question=st.text_area("Quelle notion souhaites-tu éclaircir ?",placeholder="Ex. Comment calculer un rendement de dividende ?")
    if st.button("Demander une explication",type="primary"):
        if not question.strip(): st.warning("Écris une question pour commencer.")
        else:
            terms=[]
            tokens=[w for w in question.casefold().replace("?", " ").replace(",", " ").split() if len(w)>3]
            for m in modules_data():
                for lesson in m['cours']:
                    searchable=(lesson[0]+" "+lesson[1]+" "+lesson[2]).casefold()
                    score=sum(token in searchable for token in tokens)
                    if score: terms.append((score,m,lesson))
            if terms:
                _,m,lesson=max(terms,key=lambda x:x[0])
                st.markdown(f"### {lesson[0]} · {level}")
                st.write(lesson[1])
                st.info("Exemple / repère : "+lesson[2])
                st.caption("Pour continuer, consultez le module « "+m['module']+" ». Réponse pédagogique générale, pas un conseil d'investissement.")
            else:
                st.info("Je n'ai pas trouvé de réponse fiable dans les leçons intégrées. Essaie avec les termes « action », « obligation », « dividende », « ordre » ou ouvre le glossaire.")
    st.caption("Les niveaux adaptent la présentation; le mode local ne prétend pas produire une analyse de données réelles.")
