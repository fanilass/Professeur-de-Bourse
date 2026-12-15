"""Graphiques Plotly de démonstration."""
import plotly.express as px
import pandas as pd

def demo_line():
    days=pd.date_range(end=pd.Timestamp.today().normalize(),periods=30)
    values=[100+((i*13)%19)-9+i*.16 for i in range(30)]
    return px.line(x=days,y=values,labels={"x":"Date","y":"Indice fictif"},title="Évolution pédagogique — données fictives")

def allocation_chart(items):
    df=pd.DataFrame(items)
    if df.empty: return None
    return px.pie(df,names="name",values="amount",hole=.5,title="Répartition hypothétique")
