# Agentic RAG avec LangGraph – Microsoft Dynamics 365 Business Central

## Description

Ce projet consiste à développer un système de Retrieval-Augmented Generation (RAG) agentique en utilisant LangGraph.

L'application permet de répondre à des questions sur Microsoft Dynamics 365 Business Central à partir d'une base documentaire au format PDF. Les informations pertinentes sont récupérées grâce à une base vectorielle (FAISS), puis une réponse est générée à l'aide d'un modèle de langage local (Llama 3.2 via Ollama).

## Technologies utilisées

- Python
- LangChain
- LangGraph
- FAISS
- HuggingFace Embeddings
- Ollama
- Llama 3.2

## Fonctionnement

1. Chargement du document PDF.
2. Découpage du document en plusieurs morceaux (chunks).
3. Création des embeddings.
4. Stockage des embeddings dans FAISS.
5. Recherche des passages les plus pertinents.
6. Génération d'une réponse avec le modèle Llama 3.2.
7. Affichage de la réponse à l'utilisateur.

## Architecture du graphe

START → Retrieve → Generate → END

Le graphe est composé de deux nœuds principaux :

- **Retrieve** : recherche les documents les plus pertinents dans la base vectorielle.
- **Generate** : génère une réponse à partir des documents récupérés.

Le système utilise également **MemorySaver** afin de conserver l'état de la conversation.

## Fonctionnalités

- Chargement d'une base documentaire PDF
- Découpage en chunks
- Recherche sémantique avec FAISS
- Génération de réponses avec un LLM local
- Utilisation de LangGraph
- Gestion de l'état (State)
- Mémoire de conversation (Memory)
- Outil de recherche personnalisé

## Auteur

Samia Mourjane 
Projet réalisé dans le cadre du module – IAAGENTIQUE - IIBDCC.
