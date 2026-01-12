# 📘 Documentation Technique — Sentiment Tracker
1. Présentation Générale

Sentiment Tracker est une application full-stack d’analyse de sentiment basée sur le traitement du langage naturel (NLP).

Le projet est composé de :

un backend API REST en FastAPI (Python 3.12) chargé de l’analyse du texte

un frontend web en Next.js + TypeScript chargé de l’interface utilisateur et de la visualisation des résultats

L’architecture est pensée pour être :

modulaire

facilement extensible

adaptée à une évolution SaaS

2. Architecture du Projet
sentiment-tracker/
│
├── backend/
│   ├── main.py
│   ├── requirements.txt
│   └── README.md
│
├── frontend/
│   ├── app/
│   ├── components/
│   ├── package.json
│   └── README.md
│
└── README.md (documentation globale)

3. Architecture Technique
Flux global
Utilisateur
   ↓
Frontend (Next.js)
   ↓  HTTP POST /analyze
Backend (FastAPI)
   ↓
TextBlob (NLP)
   ↓
Résultat JSON
   ↓
Frontend (Chart + UI)

4. Backend — Documentation Technique
4.1 Technologies

Python 3.12

FastAPI

TextBlob

Pydantic

Uvicorn

CORS Middleware

4.2 Lancement du serveur
uvicorn main:app --reload


Le serveur démarre sur :

http://127.0.0.1:8000

4.3 Configuration CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)


➡️ Permet au frontend Next.js de communiquer avec l’API.

4.4 Modèle de données
Requête — SentimentRequest
class SentimentRequest(BaseModel):
    text: str

Champ	Type	Description
text	string	Texte à analyser
4.5 Endpoint principal
POST /analyze
Description

Analyse la polarité émotionnelle d’un texte et retourne :

le sentiment global

un score numérique

une tendance historique simulée

Exemple de requête
{
  "text": "Ce projet est incroyable"
}

Exemple de réponse
{
  "text": "Ce projet est incroyable",
  "sentiment": "positif",
  "score": 0.82,
  "history": [0.16, 0.32, 0.48, 0.64, 0.82, 0.9, 1.0]
}

4.6 Logique d’analyse
polarity = blob.sentiment.polarity

Valeur	Interprétation
> 0.1	Positif
< -0.1	Négatif
sinon	Neutre
4.7 Génération de la tendance
history_score = [
    round(polarity * (i / 5), 2) for i in range(1, 8)
]


➡️ Simulation simple permettant l’affichage graphique.

5. Frontend — Documentation Technique
5.1 Technologies

Next.js 14 (App Router)

TypeScript

React 18

Tailwind CSS

Chart.js

react-chartjs-2

5.2 Composant principal
const Home: React.FC = () => {}

5.3 Types TypeScript
type SentimentResult = {
  text: string
  sentiment: "positif" | "negatif" | "neutre"
  score: number
  history: number[]
}


➡️ Assure une sécurité totale entre backend et frontend.

5.4 Appel API
const res = await fetch("http://127.0.0.1:8000/analyze", {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify({ text })
})

5.5 Gestion des états
State	Rôle
text	Texte utilisateur
loading	Indique l’analyse en cours
result	Résultat de l’API
chartData	Données du graphique
5.6 Visualisation graphique

Graphique Line Chart

Couleurs cohérentes avec l’UI

Animations fluides

Mise à jour dynamique

6. Sécurité & Bonnes Pratiques

Typage strict TypeScript

Validation Pydantic côté backend

CORS configuré explicitement

Séparation frontend / backend

Aucun secret exposé

7. Limitations Actuelles

Analyse basée sur règles simples

Pas de persistance des données

Pas d’authentification

Historique simulé

8. Évolutions Possibles

Modèle ML personnalisé

Stockage en base de données

Auth utilisateur

API key / rate limiting

Déploiement cloud

Version SaaS

9. Objectif Pédagogique

Ce projet a pour but :

d’apprendre le full-stack moderne

de comprendre l’intégration IA

de servir de base à un produit réel

10. Auteur

Leonel Mbounou
Développeur Full-Stack & IA
Objectif : construire des produits IA utiles et scalables 🚀