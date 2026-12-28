# TP7 : ressources (version du 25 décembre 2026)

| Dossier ou fichier | Pour qui | Contenu |
|---|---|---|
| `DEMARCHE_TP7_TP8.md` | Tous | La démarche à suivre complète des TP7 et TP8, à jour |
| `documents/AIDE-MEMOIRE_TP7.md` | Étudiants | Les commandes par contrôle, les variables de `.env`, les pièges |
| `enseignant/CORRIGE_TP7.md` | Enseignant, à J+1 | Valeurs de référence, barème détaillé, réponses aux questions |
| `code/sentiment-app/` | Tous | Le code du TP7 et des interfaces, tel qu'il est dans le dépôt GitHub au 23 décembre, avec la nouvelle version de l'assistant |

## Le dossier `code/sentiment-app`

Il reprend la structure du dépôt :
- les dossiers `llm`, `rag`, `api`, `ui`, `dashboard`, `scripts`, `tests`, `data/corpus`, `data/eval`, `pieges` et `docs` ;
- les fichiers `outils_tp7.ps1`, `verif_tp7.py`, `lancer_tableau.ps1`, `ajouter_document.ps1`, `requirements-rag.txt` et `.env.rag.example`.

Trois fichiers sont plus récents que le dépôt GitHub :
- `ui/rag_app.py` : la version avec les onglets Interroger et Corpus ;
- `scripts/tester_rag_app.py` : le test automatique de l'assistant ;
- `ajouter_document.ps1` : la gestion du corpus en une commande.

Ces trois fichiers sont aussi dans `TP7_mise_a_jour_interfaces.zip`, qui se décompresse directement dans le dépôt.

**Ne copiez pas tout le dossier par-dessus un dépôt existant.** Vous écraseriez votre `api/main.py` et vos autres modifications. Copiez seulement les fichiers qui manquent.

## Ce qui n'est pas dans cette archive

Les documents suivants restent dans le projet « Développement et déploiement d'applications intelligentes » :
- `TP7/TP7_marche_a_suivre.md` : la marche à suivre détaillée d'origine, mot par mot ;
- `TP7/TP7_prerequis.md` ;
- `TP7/tp7-suite.md` ;
- `Cours/SYNTHESE_TP6_TP7.md`.

La démarche de cette archive les remplace pour le déroulé.

Le support du cours et l'extension FAISS (`index_faiss.py`, `test_rag_faiss.py`) restent dans le paquet d'origine du TP7. `.env`, `models/*.joblib` et `data/chroma/` ne sont jamais fournis : ils se créent sur chaque poste.
