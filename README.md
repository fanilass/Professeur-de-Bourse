# Mon professeur de bourse — BRVM

Application éducative Streamlit pour découvrir la bourse, la BRVM et les notions d'investissement. Le contenu s'adresse aux débutants et progresse vers des notions intermédiaires. Elle ne constitue pas un conseil financier.

## Démarrage sous Windows

1. Installez Python 3.11 ou une version compatible, en activant l'option d'ajout au PATH.
2. Ouvrez PowerShell dans le dossier du projet.
3. Créez un environnement puis installez les dépendances :

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```

L'application s'ouvre dans le navigateur à l'adresse locale indiquée par Streamlit. Au premier lancement, utilisez un pseudo. La progression et les opérations virtuelles sont enregistrées dans `data/professeur_bourse.db`.

## Installer sur Android ou iPhone

L'application peut être ajoutée à l'écran d'accueil depuis son adresse web publique sécurisée (HTTPS). Le manifeste et les icônes sont servis par Streamlit depuis `static/`; l'option de fichiers statiques est activée dans `.streamlit/config.toml`.

- **Android** : ouvrez le site dans Chrome. Touchez le bouton « Installer l'application » lorsqu'il apparaît, ou utilisez le menu **⋮ → Installer l'application / Ajouter à l'écran d'accueil**.
- **iPhone / iPad** : ouvrez le site dans Safari, touchez **Partager → Sur l'écran d'accueil → Ajouter**.

L'installation crée un raccourci plein écran vers l'application web; elle ne publie pas une application native dans Google Play ou l'App Store. Une connexion Internet reste nécessaire. En développement local, `localhost` convient au navigateur du même ordinateur, mais un téléphone doit pouvoir joindre le serveur sur le réseau local; l'installation en production doit utiliser HTTPS.

## Déploiement sur Streamlit Community Cloud

1. Publiez ce dossier dans un dépôt GitHub.
2. Dans Streamlit Community Cloud, créez une application depuis ce dépôt et sélectionnez `app.py` comme fichier principal. L'URL Cloud en HTTPS permet l'installation mobile.
3. Ajoutez `ADMIN_PASSWORD` dans les secrets de l'application si l'espace administrateur est nécessaire :

```toml
ADMIN_PASSWORD = "choisir-un-secret-long"
```

4. Déployez puis ouvrez l'URL fournie.

Le stockage SQLite de Streamlit Cloud peut être éphémère lors d'un redéploiement ou d'un redémarrage. La base locale convient à la démonstration et à un seul environnement; une base de données managée est à prévoir pour un service multi-utilisateur durable. Le mot de passe administrateur doit être conservé dans les secrets, jamais dans le code.

## Parcours et fonctionnalités

- 12 modules, cours courts et exemples en FCFA;
- recherche de cours, favoris de session, historique de progression par pseudo;
- espace professeur en mode local, sans service IA externe;
- calculateur dividendes, simulateur obligataire et allocation hypothétique;
- portefeuille virtuel de départ à 1 000 000 FCFA, achats/ventes et historique;
- quiz noté sur 100, seuil d'attestation pédagogique à 70/100;
- glossaire et attestation exportables en PDF;
- espace d'administration pour ajouter/supprimer cours, questions et cas pratiques;
- données de démonstration CSV; aucun flux de cours en direct.

## Données, limites et sources

Les cours DEMO de `data/societes.csv`, la courbe d'indice et les transactions sont fictifs et ne sont pas des cours réels de la BRVM. L'application ne transmet aucun ordre réel. Les simulateurs excluent notamment frais et fiscalité, sauf indication contraire. Pour toute donnée réelle ou règle à jour, consulter directement la BRVM, l'AMF-UMOA, la BCEAO, UMOA-Titres et les publications des émetteurs. Aucun cours ou extrait réglementaire n'est présenté comme une donnée officielle intégrée.

Les formats sources de contenu sont `data/cours.json`, `data/quiz.json`, `data/exercices.json` et `data/societes.csv`. Les fichiers CSV et Excel peuvent être préparés dans ce format en vue d'une future connexion à des données officielles; l'application ne prétend pas synchroniser ces sources.

## Structure

```text
app.py, config.py, requirements.txt
modules/      pages Streamlit et rendu partagé
utils/        calculs, SQLite, graphiques et PDF
data/         leçons, quiz, exercices et valeurs DEMO
static/       manifeste PWA et icônes d'installation mobile
```

## Attention

Les gains affichés sont des hypothèses mathématiques, pas une promesse de rendement, ni une recommandation personnalisée. L'attestation est une attestation de participation pédagogique locale, pas un diplôme ni une certification de la BRVM.
