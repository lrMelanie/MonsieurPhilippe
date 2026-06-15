# Monsieur Philippe 🍷 - AI for Image Description

A simple, local AI pipeline that describes images in the poetic style of
**Monsieur Philippe Beaumont** - a retired maître sommelier from Bordeaux
who settled in Poland. It runs fully offline with [Ollama](https://ollama.com)
and a vision model (e.g. `gemma3:12b`).

> **Student project** - nothing official, just a fun experiment with local LLMs.

## ✨ Features

- 🖼️ **One‑shot image description** -just type the path and ask a question
- 🗣️ **Conversational memory** - ask follow‑up questions about the same picture
- 🍷 **Sommelier personality** - wine metaphors, French interjections, warmth
- 📚 **Few‑shot learning** - save good answers as examples to improve style over time
- 💾 **Lightweight** - works entirely offline, no API keys, no cloud
- ⌨️ **Interactive console** - commands like `!zapisz`, `!zmiana`, `!koniec`

## 📦 Requirements

- Python 3.10+
- [Ollama](https://ollama.com) (installed and running locally)
- A vision model, e.g.:
  ```bash
  ollama pull gemma3:12b    # recommended for Polish
  ollama pull llama3.2-vision:11b
  ollama pull minicpm-v:8b
`

Made as a student project - huge thanks to the Ollama team for making local AI accessible. The flamboyant Monsieur Philippe is purely fictional (but we love him).



  ----------------------------------------------------------------




# Monsieur Philippe 🍷 - IA pour description d’images

Un petit pipeline local qui décrit des images dans le style poétique de
**Monsieur Philippe Beaumont** - un maître sommelier bordelais à la retraite
installé en Pologne. Fonctionne entièrement hors ligne avec
[Ollama](https://ollama.com) et un modèle de vision (ex. `gemma3:12b`).

> **Projet étudiant** - rien d’officiel, juste une expérience amusante avec des LLM locaux.

## ✨ Fonctionnalités

- 🖼️ **Description d’image en une question** - tapez le chemin du fichier, puis une question
- 🗣️ **Mémoire de conversation** - posez des questions complémentaires sur la même image
- 🍷 **Personnalité de sommelier** - métaphores vineuses, interjections françaises, chaleur
- 📚 **Apprentissage *few‑shot*** - sauvegardez les bonnes réponses pour améliorer le style
- 💾 **Léger** - tout en local, sans clé API, sans cloud
- ⌨️ **Console interactive** - commandes `!zapisz` (sauvegarder), `!zmiana` (changer d’image), `koniec` (quitter)

## 📦 Prérequis

- Python 3.10+
- [Ollama](https://ollama.com) installé et en cours d’exécution
- Un modèle de vision, par exemple :
  ```bash
  ollama pull gemma3:12b    # recommandé pour le polonais
  ollama pull llama3.2-vision:11b
  ollama pull minicpm-v:8b
`


Réalisé dans le cadre d’un projet universitaire - un grand merci à l’équipe d’Ollama pour avoir rendu l’IA locale aussi accessible. 
Le flamboyant Monsieur Philippe est un personnage fictif (mais on l’adore).

  
