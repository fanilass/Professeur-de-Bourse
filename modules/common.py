"""Rendu partagé des modules pédagogiques."""
import json
from pathlib import Path
import streamlit as st
from utils.database import completed, mark_complete
from utils.calculations import dividend, bond, portfolio
from utils.charts import demo_line, allocation_chart
from utils.pdf_generator import glossary_pdf
from config import DEMO_NOTICE, UEMOA

DATA=Path(__file__).resolve().parents[1]/"data"/"cours.json"
def modules_data():
    return json.loads(DATA.read_text(encoding="utf-8"))

def render_module(title, username):
    data=next((m for m in modules_data() if m["module"]==title),None)
    if not data: st.info("Choisissez un module dans le menu."); return
    st.title(title)
    done=completed(username)
    lessons=data["cours"]
    st.session_state.last_course=f"{title} — {lessons[0][0]}" if lessons else title
    st.progress(sum((title,x[0]) in done for x in lessons)/max(1,len(lessons)),text="Progression du module")
    for name,body,example in lessons:
        with st.expander(name,expanded=False):
            st.write(body); st.info("💡 Exemple : "+example)
            st.session_state.setdefault("favorites",set())
            favorite_key=(title,name)
            if favorite_key in st.session_state.favorites:
                if st.button("★ Retirer des favoris",key=f"fav_{title}_{name}"): st.session_state.favorites.remove(favorite_key); st.rerun()
            elif st.button("☆ Ajouter aux favoris",key=f"fav_{title}_{name}"):
                st.session_state.favorites.add(favorite_key); st.rerun()
            key=f"done_{title}_{name}"
            if (title,name) in done: st.success("Cours terminé")
            elif st.button("Marquer ce cours comme terminé",key=key): mark_complete(username,title,name); st.rerun()
    n=title.split(" ·")[0]
    if n=="2":
        st.subheader("Les huit pays de l'UEMOA")
        cols=st.columns(4)
        for i,country in enumerate(UEMOA): cols[i%4].metric(f"Pays {i+1}",country)
    if n=="3": render_glossary()
    if n=="4": render_dividend()
    if n=="5": render_bond()
    if n=="9": render_portfolio()
    if n=="8": st.plotly_chart(demo_line(),use_container_width=True)
    if n=="10": render_simulator(username)

def render_glossary():
    st.subheader("Dictionnaire boursier")
    terms=[]
    for m in modules_data():
        if m["module"].startswith("3 ·"):
            terms=[(x[0],x[1]+" Exemple : "+x[2]) for x in m["cours"]]
    q=st.text_input("Rechercher une notion",key="glossary_search").casefold()
    shown=[x for x in terms if q in (x[0]+x[1]).casefold()]
    for term,definition in shown: st.markdown(f"**{term}** — {definition}")
    st.download_button("Télécharger le glossaire (PDF)",glossary_pdf(terms),"glossaire_boursier.pdf","application/pdf")

def render_dividend():
    st.subheader("Calculateur d'actions et dividendes")
    a,b,c=st.columns(3)
    shares=a.number_input("Nombre d'actions",1,100000,10,key="div_n")
    price=b.number_input("Prix d'achat unitaire (FCFA)",0.0,100000000.0,5000.0,key="div_p")
    div=c.number_input("Dividende brut/action (FCFA)",0.0,10000000.0,400.0,key="div_d")
    variation=st.slider("Variation hypothétique du cours (%)",-80,100,0,key="div_v")
    r=dividend(shares,price,div,variation)
    cols=st.columns(4)
    cols[0].metric("Montant investi",f"{r['invested']:,.0f} FCFA")
    cols[1].metric("Dividende brut",f"{r['gross_dividend']:,.0f} FCFA")
    cols[2].metric("Rendement brut indicatif",f"{r['yield_pct']:.2f}%")
    cols[3].metric("Valeur théorique",f"{r['market_value']:,.0f} FCFA",f"{r['pnl']:+,.0f} FCFA")
    st.caption("Calcul indicatif, avant frais et fiscalité. Les dividendes et cours futurs ne sont pas garantis.")

def render_bond():
    st.subheader("Simulateur obligataire pédagogique")
    a,b,c,d=st.columns(4)
    amount=a.number_input("Montant investi (FCFA)",1000.0,1e10,100000.0,key="bond_a")
    rate=b.number_input("Taux de coupon (%)",0.0,100.0,6.0,key="bond_r")
    years=c.number_input("Durée (années)",1.0,50.0,5.0,key="bond_y")
    freq=d.selectbox("Paiements par an",[1,2,4,12],index=1,key="bond_f")
    r=bond(amount,rate,years,freq)
    st.metric("Coupon estimé par échéance",f"{r['coupon']:,.0f} FCFA")
    st.metric("Intérêts estimés cumulés",f"{r['interest']:,.0f} FCFA")
    st.metric("Total théorique avec principal",f"{r['total']:,.0f} FCFA")
    st.caption("Hypothèse : principal remboursé à l'échéance, coupons constants; hors défaut, prix secondaire, frais et fiscalité.")

def render_portfolio():
    st.subheader("Répartir un capital — simulation")
    total=st.number_input("Capital à répartir (FCFA)",1000.0,1e12,500000.0,key="alloc_total")
    items=[]; cols=st.columns(3)
    names=["Action Démo A","Action Démo B","Obligation Démo"]
    for i,name in enumerate(names):
        amt=cols[i].number_input(name,0.0,float(total),float(total/3),key=f"alloc_{i}")
        ret=cols[i].number_input("Rendement hypothétique (%)",-100.0,100.0,[8.0,4.0,5.0][i],key=f"alloc_ret_{i}")
        items.append({"name":name,"amount":amt,"return_pct":ret})
    rows=portfolio(items)
    if sum(x["amount"] for x in rows)>total: st.warning("La somme répartie dépasse le capital indiqué.")
    else:
        st.dataframe([{"Actif":x["name"],"Montant FCFA":x["amount"],"Poids %":round(x["weight"],1),"Gain hypothétique FCFA":round(x["estimated_gain"])} for x in rows],hide_index=True,use_container_width=True)
        fig=allocation_chart([{"name":x["name"],"amount":x["amount"]} for x in rows if x["amount"]>0])
        if fig: st.plotly_chart(fig,use_container_width=True)
        st.metric("Résultat hypothétique",f"{sum(x['estimated_gain'] for x in rows):,.0f} FCFA")
    st.caption("Scénario fictif, ce n'est pas une recommandation ni une prévision.")

def render_simulator(username):
    from utils.database import trades, add_trade
    st.warning("Simulation virtuelle uniquement : aucun ordre réel n'est transmis. Prix fictifs.")
    st.caption(DEMO_NOTICE)
    import pandas as pd
    df=pd.read_csv(Path(__file__).resolve().parents[1]/"data"/"societes.csv")
    if "cash" not in st.session_state: st.session_state.cash=1_000_000
    st.metric("Solde virtuel",f"{st.session_state.cash:,.0f} FCFA")
    a,b,c=st.columns(3)
    symbol=a.selectbox("Valeur fictive",df.symbole,key="sim_sym")
    quantity=b.number_input("Quantité",1,100000,1,key="sim_qty")
    side=c.selectbox("Opération",["ACHAT","VENTE"],key="sim_side")
    row=df[df.symbole==symbol].iloc[0]; price=float(row.prix_fcfa)
    st.write(f"{row.nom} · {row.secteur} · {price:,.0f} FCFA (fictif)")
    history=trades(username)
    holdings={}
    for sym,s,q,p,_ in history: holdings[sym]=holdings.get(sym,0)+(q if s=="ACHAT" else -q)
    if st.button("Valider l'opération virtuelle",key="sim_submit"):
        cost=price*quantity; held=holdings.get(symbol,0)
        if side=="ACHAT" and cost>st.session_state.cash: st.error("Solde virtuel insuffisant.")
        elif side=="VENTE" and quantity>held: st.error("Quantité insuffisante dans le portefeuille virtuel.")
        else:
            st.session_state.cash+=(-cost if side=="ACHAT" else cost)
            add_trade(username,symbol,side,int(quantity),price); st.rerun()
    history=trades(username)
    holdings={}
    for sym,s,q,p,_ in history: holdings[sym]=holdings.get(sym,0)+(q if s=="ACHAT" else -q)
    st.subheader("Positions virtuelles")
    st.dataframe([{"Valeur":sym,"Quantité":q,"Cours démo FCFA":float(df[df.symbole==sym].iloc[0].prix_fcfa),"Valeur FCFA":q*float(df[df.symbole==sym].iloc[0].prix_fcfa)} for sym,q in holdings.items() if q>0],hide_index=True,use_container_width=True)
    st.subheader("Historique des opérations")
    st.dataframe([{"Valeur":r[0],"Sens":r[1],"Quantité":r[2],"Prix fictif":r[3],"Date":r[4]} for r in history],hide_index=True,use_container_width=True)
    st.plotly_chart(demo_line(),use_container_width=True)

QUIZ_DATA=DATA.with_name("quiz.json")
def render_quiz():
    st.title("Quiz de révision")
    questions=json.loads(QUIZ_DATA.read_text(encoding="utf-8"))
    if not questions: st.info("Aucun quiz n'est disponible actuellement."); return
    answers=[]
    for i,q in enumerate(questions):
        answers.append(st.radio(f"{i+1}. {q['question']}",q['options'],key=f"quiz_{i}"))
    if st.button("Calculer mon résultat",key="quiz_submit_button"):
        correct=sum(a==q['options'][q['answer']] for a,q in zip(answers,questions))
        score=round(correct/len(questions)*100)
        st.session_state.quiz_score=score; st.session_state.quiz_correct=correct
        st.session_state.quiz_answers=answers
    if "quiz_score" in st.session_state:
        score=st.session_state.get("quiz_score",0)
        saved_answers=st.session_state.get("quiz_answers",answers)
        correct=st.session_state.get("quiz_correct")
        if correct is None:
            correct=sum(a==q['options'][q['answer']] for a,q in zip(saved_answers,questions))
            st.session_state.quiz_correct=correct
            st.session_state.quiz_answers=saved_answers
        st.metric("Note",f"{score}/100"); st.write(f"{correct} bonne(s) réponse(s), {len(questions)-correct} à revoir.")
        st.progress(score/100,text="Maîtrise pédagogique")
        for i,q in enumerate(questions):
            is_correct=i<len(saved_answers) and saved_answers[i]==q['options'][q['answer']]
            st.success(f"{i+1}. {q['explanation']}") if is_correct else st.error(f"{i+1}. {q['explanation']}")
        if score>=70:
            from utils.pdf_generator import certificate_pdf
            name=st.session_state.get("learner_name","Apprenant")
            st.download_button("Télécharger mon attestation pédagogique",certificate_pdf(name,score),"attestation_pedagogique.pdf","application/pdf")
        else: st.info("Le seuil est de 70/100. Reprenez les modules et recommencez le quiz.")

def render_practice():
    st.title("Cas pratiques corrigés")
    exercises=json.loads(DATA.with_name("exercices.json").read_text(encoding="utf-8"))
    for item in exercises:
        with st.expander(item['title']):
            st.write(item['question']); st.text_input("Votre réponse (facultatif)",key=f"answer_{item['title']}")
            if st.toggle("Afficher la correction",key=f"show_{item['title']}"): st.info(item['answer'])
