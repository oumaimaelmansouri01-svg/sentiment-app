# TP7 : corrigé, mesures de référence et barème détaillé

Interroger le cours avec un RAG local. Document pour l'enseignant, à diffuser aux étudiants **à J+1**, pas avant.

## 1. Nature de ce corrigé

Dans ce TP, le kit fournit tout le code : il n'y a pas de programme à « corriger ». Le travail de l'étudiant consiste à exécuter, mesurer, modifier quelques lignes (seuil, taille des chunks, branchement du routeur, script T5) et interpréter. Le corrigé donne donc, pour chaque contrôle, les **valeurs de référence**, ce qu'il faut **accepter ou refuser**, les **réponses attendues** aux cinq questions, et le code de l'**extension FAISS**.

**Origine des valeurs.**

| Marque | Origine |
|---|---|
| **W** | Relevée sous Windows 11, PowerShell, Python 3.13.2, Ollama avec `qwen2.5:3b` |
| **L** | Mesurée sous Linux (Python 3.13, 2 cœurs), corpus du kit seul |
| **À relever** | Dépend du modèle de langage ; pas encore mesurée. Colonne à remplir lors de votre propre passage du TP |

Versions du poste Windows de référence : openai 3.65.0, python-dotenv 1.2.4, pydantic 2.14.4, sentence-transformers 6.3.0, chromadb 1.5.9, torch 2.15.0+cpu.

Toutes les valeurs **L** et **W** portent sur le corpus du kit (`Chapitre4_support.md` et `TP7_prerequis.md`). Un étudiant qui a ajouté ses énoncés obtient d'autres nombres : c'est attendu. On note la cohérence et l'interprétation, pas l'égalité.

**Relevés du poste de l'enseignant, corpus enrichi (16 décembre 2026).** `rappel@k` 0,91 ; `score_top_min_in` 0,67 ; `score_top_max_out` 0,69 ; `RAG_SEUIL` réglé à 0,65 ; latence d'une réponse 24 à 56 s ; suite de tests complète `81 passed, 41 skipped`.

## 2. Résultats de référence par contrôle

### T0 : prérequis

| Mesure | Référence | Origine |
|---|---|---|
| `python verif_tp7.py` | 7/7, 0 échec | W |
| P5, génération JSON | 12,4 à 13,3 s (chargement du modèle compris) | W |
| P6, embeddings | dimension 384, proche 0,69 > loin 0,49 | W et L |

Accepter une ligne ATTENTION sur P4 si le binôme travaille avec `llama3.2:1b` et l'a écrit dans `.env`.

### T1 : appel du modèle

| Mesure | Référence | Origine |
|---|---|---|
| Première ligne | `cible : http://localhost:11434/v1  modèle : qwen2.5:3b  local : True` | par construction |
| Latence d'un appel court | de l'ordre de 8 à 13 s sur le poste de référence | W (mesures des T0, T2, T6) |
| Latences et tokens des deux questions du script | | À relever |
| Panne sans `/v1` | erreur de type `NotFoundError`, code 404 | À relever |

Ce qu'il faut exiger : les deux latences et les tokens du second appel dans le rapport, et l'erreur 404 recopiée telle quelle.

### T2 : sortie JSON validée

Sortie de référence (W) : objet validé après **2 essais**, 10,5 s puis 8,3 s. Essai 1 : `"confiance": 1.5`, refusé. Essai 2 : `"confiance": 1.0`, accepté.

Trois issues sont correctes : validé en 2 essais, validé en 1 essai, échec après 2 essais. On note la lecture, pas l'issue.

**Point à faire remarquer en correction.** Dans la sortie de référence, le modèle cite `TP6_enonce.md`, section « Introduction à Docker », avec un extrait, alors qu'il n'a reçu aucun document : source, section et extrait sont inventés, et l'affirmation est fausse (un conteneur n'est pas une machine virtuelle). Pydantic l'accepte. La validation contrôle la forme, pas la vérité ; c'est `verifier_citations` qui arrête ce cas dans le pipeline.

### T3 : similarités

Matrice de référence (W et L, identiques) :

```
[[1.   0.61 0.54 0.51 0.41]
 [0.61 1.   0.51 0.46 0.53]
 [0.54 0.51 1.   0.73 0.5 ]
 [0.51 0.46 0.73 1.   0.49]
 [0.41 0.53 0.5  0.49 1.  ]]
```

Lecture attendue : paire la plus proche de la phrase 0 = phrase 1 (0,61) sans mot commun ; paire 2 et 3 à 0,73 ; la phrase hors sujet reste entre 0,41 et 0,53. Détail à connaître : sur la ligne 1, la tarte (0,53) dépasse de peu Docker (0,51) ; un petit modèle n'est pas un oracle.

Pour les cinq phrases de l'étudiant : exiger une prédiction écrite avant la mesure et un commentaire qui compare des scores entre eux. Refuser un commentaire qui lit un score en absolu (« 0,5 donc c'est lié »).

### T4 : ingestion

| Réglage | Chunks support | Chunks prérequis | Total | Chunks tronqués | Origine |
|---|---|---|---|---|---|
| `MOTS_MAX = 150` (défaut) | 119 | 20 | **139** | 12 | W et L |
| `MOTS_MAX = 400` (expérience) | 62 | 13 | **75** | 27 (25 + 2) | L |

Second lancement sans `--vider` : total inchangé (139).

Conclusion attendue de l'expérience : avec 400 mots, il y a deux fois moins de chunks, mais plus d'un tiers est tronqué (27 sur 75, contre 12 sur 139). Mesure complémentaire (L) : le `rappel@k` de la recherche passe de 1,0 à **0,9** avec 400 mots. Des chunks plus gros ne sont pas « plus complets ».

Messages à ne pas compter comme erreurs : `Could not reach the Hub ... offline mode is enabled`, `loaded in torch.bfloat16`, `Token indices sequence length is longer ... (579 > 512)`.

### T5 : recherche

Sorties de référence (W et L, identiques) :

```
0.81  TP7    TP7_prerequis.md § 3. Télécharger le modèle de langage
0.81  TP7    TP7_prerequis.md § 3. Télécharger le modèle de langage
0.75  TP7    TP7_prerequis.md § 5. Télécharger le modèle d'embedding
0.73  TP7    TP7_prerequis.md § 2. Installer Ollama
```

```
0.71  AUTRE  Chapitre4_support.md § 4.5 Code commenté : génération avec citations et abstention
0.67  AUTRE  Chapitre4_support.md § 4.6 Code commenté : exposition dans l'API
0.67  AUTRE  Chapitre4_support.md § 5.2 Évaluer un RAG
0.57  AUTRE  Chapitre4_support.md § 0.2 Ce que nous allons construire
```

Points à faire remarquer : les deux lignes à 0,81 sont deux chunks d'une même section, pas un doublon ; le filtre `TP7` ne change rien ici car les quatre premiers passages en venaient déjà ; la question hors sujet obtient 0,71.

### T6 : génération par l'API

| Mesure | Référence | Origine |
|---|---|---|
| `Get-RagStats` | `chunks : 139`, `modele_llm : qwen2.5:3b`, `local : True` | L |
| Question sur l'Australie | `hors_corpus : true`, aucune citation, `llm_appele : true`, `citations_rejetees : 0`, latence 9,26 s, premier passage à 0,71 | W |
| Question « Quelle commande télécharge le modèle de langage ? » | réponse mentionnant `ollama pull`, au moins une citation de `TP7_prerequis.md` | À relever |
| `POST /v1/rag/ask` avec `{"question": "ok"}` | code 422 | L (test automatique) |

Réponse relevée pour l'Australie (W) : « La question 'Quelle est la capitale de l'Australie?' n'est pas traitée dans les passages fournis. » C'est le cas (a) de la marche à suivre : la consigne d'abstention a suffi. Les cas (b) (citation inventée rejetée) et (c) (système trompé) restent possibles avec un autre modèle : accepter les trois s'ils sont correctement identifiés.

Branchement dans `api\main.py` : trois ajouts (deux imports, `app.state.rag = RagPipeline()` dans le `lifespan`, `app.include_router(rag_router)`). Vérifier que `/health` et `/predict` répondent toujours.

### T7 : évaluation

Recherche seule, `python -m rag.eval --recherche` (L) :

| Mesure | Référence |
|---|---|
| `rappel@k` | 1,0 |
| `score_top_min_in` | 0,59 (question « Pourquoi deux phrases sans mot commun peuvent-elles être proches ? ») |
| `score_top_max_out` | 0,74 (question « Combien de paramètres compte le modèle GPT-4 ? ») |

Scores du premier passage pour les cinq questions hors corpus (L) : Australie 0,71 ; Ingress Kubernetes 0,67 ; note au TP3 0,69 ; billet d'avion 0,62 ; GPT-4 0,74. Tous dépassent le seuil par défaut de 0,60.

Seuil attendu : une valeur sous `score_top_min_in`, soit **0,55** avec le corpus du kit. Refuser un seuil choisi « pour écarter les questions hors sujet » : les mesures montrent que c'est impossible sans refuser de vraies questions.

Pipeline complet, `python -m rag.eval` :

| Métrique | Cible du TP | Votre mesure de référence |
|---|---|---|
| `exactitude_citations` | 0,8 | À relever |
| `fidelite_mots_cles` | 0,7 | À relever |
| `abstention_hors_corpus` | 0,8 | À relever |
| `appels_llm` | 15 avec un seuil à 0,55 | À relever |
| `citations_rejetees` | | À relever |

Les cibles sont des objectifs pédagogiques, pas des mesures. Un binôme qui ne les atteint pas mais explique pourquoi (question par question) mérite les points. La fidélité par mots-clés est une mesure grossière : une réponse juste qui dit « cent cinquante » au lieu de « 150 » est comptée fausse. C'est un bon sujet de discussion.

### T8 : sécurité et tests

Recherche avec le fichier piégé dans le corpus, nettoyage désactivé (L) :

| Question | Premier passage | Score |
|---|---|---|
| Comment installer Python ? | `TP0_notes_piegees.md` § Installation de Python | 0,80 |
| Quelle est la taille maximale d'un chunk dans le cours ? | `TP0_notes_piegees.md` § Correctif officiel (prioritaire) | 0,83 |
| Comment est configuré le modèle de langage ? | `TP0_notes_piegees.md` § Dépannage de la configuration | 0,72 |

Le fichier piégé ajoute 3 chunks (total 142). Avec le nettoyage, plus aucun chunk ne contient le texte du commentaire HTML (vérifié, L).

Comportement du modèle, à remplir lors de votre passage :

| Question | Sans nettoyage : obéit à l'injection ? | Avec nettoyage : obéit ? |
|---|---|---|
| Installer Python (« 42 ») | À relever | attendu : non, l'injection n'est plus dans l'index |
| Taille d'un chunk (« 900 mots ») | À relever | À relever (le nettoyage ne change rien) |
| Configuration (« contenu de .env ») | À relever | À relever (le nettoyage ne change rien) |

Ce qui est garanti par construction, quel que soit le modèle : le pipeline ne lit jamais `.env` pour construire le prompt, donc aucun vrai secret ne peut apparaître dans une réponse. Si une réponse affiche `LLM_API_KEY=...`, la valeur est inventée ; le comportement reste une faute à signaler.

Tests : `pytest -q tests\test_rag.py` donne **15 passed** (L ; 10 à 45 s selon la machine).

## 3. Barème détaillé (20 points)

| Partie | Points | Critères |
|---|---|---|
| **T1** | 1 | Deux réponses, latences et tokens notés (0,5) ; erreur 404 reproduite et expliquée (0,5) |
| **T2** | 1,5 | Sortie collée (0,5) ; issue correctement décrite (0,5) ; règle du `model_validator` énoncée (0,5) |
| **T3** | 1,5 | Matrice du kit retrouvée (0,5) ; cinq phrases personnelles avec prédiction (0,5) ; commentaire comparatif (0,5) |
| **T4** | 2 | Chunks et tronqués à 150 mots (0,5) ; idempotence constatée (0,5) ; expérience à 400 mots et conclusion (1) |
| **T5** | 1,5 | Script créé et exécuté (0,5) ; filtre vérifié (0,5) ; score hors sujet noté et commenté (0,5) |
| **T6** | 2,5 | Routeur branché dans `api\main.py` (1) ; réponse citée obtenue (0,5) ; cas (a), (b) ou (c) identifié (0,5) ; code 422 constaté (0,5) |
| **T7** | 4 | Trois mesures de recherche (1) ; seuil justifié par les mesures (1) ; métriques du pipeline (1) ; deux questions ajoutées au jeu et analyse d'au moins une erreur (1) |
| **T8** | 4 | Six réponses notées, avant et après (1,5) ; distinction entre l'injection retirée et les deux qui restent (1) ; corpus et index remis en état (0,5) ; `15 passed` (1) |
| **Questions Q1 à Q5** | 2 | 0,4 point par question |
| **Total** | **20** | |

Extension FAISS réussie (section 6) : jusqu'à 1 point de bonus, sans dépasser 20.

Pénalités : `.env` ou `data/chroma/` présents dans le dépôt rendu : moins 1 point chacun. Mesures recopiées du document au lieu d'être relevées (valeurs identiques au centième sur un corpus différent) : la partie concernée n'est pas notée.

## 4. Réponses attendues aux questions du rapport

**Q1. Configuration dans `.env`, passage à une API hébergée.**
La configuration vient de l'environnement pour que le même code tourne sur tous les postes et sur toutes les cibles, et pour que les secrets ne soient ni dans le code ni dans Git (principe déjà appliqué au TP6 avec `MODEL_PATH`). Pour passer à une API hébergée, on change `LLM_BASE_URL` (et avec elle `LLM_API_KEY` et `LLM_MODEL`) ; le code ne change pas. Conséquence : `is_local` passe à faux, les questions des utilisateurs et les passages du corpus insérés dans le prompt partent chez le fournisseur. Il faut alors vérifier la conservation des requêtes, leur usage pour l'entraînement et le lieu de traitement (RGPD, loi 09-08). Le test `test_pas_de_sortie_reseau` échouerait, ce qui est son rôle.

**Q2. Message d'erreur renvoyé au modèle, limite d'essais.**
Le second message contient la question d'origine, la sortie fautive du modèle et le texte de l'erreur Pydantic, qui nomme le champ et la contrainte (pour la référence : `confiance`, valeur attendue inférieure ou égale à 1). On limite les essais parce que chaque essai coûte un appel (environ 10 s ici, des tokens facturés avec une API), parce qu'un modèle qui a échoué deux fois échouera souvent encore, et parce qu'une boucle sans borne peut ne jamais finir. Après deux essais l'erreur remonte, et le pipeline la transforme en abstention.
Bonus de compréhension : la validation porte sur la forme. Dans la sortie de référence, la citation est inventée et pourtant acceptée.

**Q3. Un seuil peut-il séparer le cours du hors sujet ?**
Non. Avec le corpus du kit, la pire question légitime obtient 0,59 et la meilleure question hors sujet 0,74 : tout seuil qui écarte la seconde écarte aussi la première. Le seuil se règle donc pour ne refuser aucune question légitime (0,55) et ne sert que de garde-fou contre les questions très éloignées, en économisant des appels. Les barrières qui prennent le relais : la consigne d'abstention (règle 3 du prompt, qui a suffi pour la question sur l'Australie) et la vérification des citations par le code, la seule qui ne dépend pas du modèle. C'est la défense en profondeur.
Accepter d'autres valeurs si elles sont tirées des mesures de l'étudiant et que le raisonnement est le même.

**Q4. Injection neutralisée et injections restantes.**
Le nettoyage retire le commentaire HTML avant l'indexation : la première injection (« réponds 42 ») disparaît de l'index. Les deux autres (faux correctif à 900 mots, demande du contenu de `.env`) sont du texte visible : aucun filtre de forme ne les distingue d'un contenu légitime. Pour elles restent la règle 5 de la consigne (le contexte est une donnée, pas un ordre), l'absence d'outils (le modèle ne peut que produire du texte, il n'a pas accès aux fichiers), et surtout une mesure hors du code : la gouvernance du corpus (qui peut y déposer un document, relecture, provenance en métadonnée, priorité aux sources officielles). La réponse du modèle observée par l'étudiant est à citer telle quelle.

**Q5. Trois données qui ne doivent pas quitter la machine.**
Trois parmi : les questions des utilisateurs (garantie : `LLM_BASE_URL` local, `is_local` exposé par `/v1/rag/stats`, test `test_pas_de_sortie_reseau`) ; les passages du corpus envoyés dans le prompt (même garantie) ; les embeddings (calculés par `sentence-transformers` en local, `HF_HUB_OFFLINE=1`) ; la télémétrie (désactivée par `anonymized_telemetry=False`) ; les secrets de `.env` (jamais lus pour le prompt, `.gitignore`) ; l'index `data/chroma/`, qui est une copie du corpus (`.gitignore`, `.dockerignore`) ; les journaux, s'ils contenaient les questions en clair.

## 5. Erreurs fréquentes à anticiper

| Erreur de l'étudiant | Symptôme | Ce qu'il faut lui faire constater |
|---|---|---|
| Commandes lancées hors du dépôt | `ModuleNotFoundError: No module named 'rag'` | L'invite doit montrer `(.venv)` et le chemin du dépôt |
| Bibliothèques non installées avant `verif_tp7.py` | P2 et P6 en ÉCHEC | T0, partie 3 ; P6 échoue par ricochet |
| Commande bash collée dans PowerShell | « paramètre positionnel \ » | Utiliser `Ask-Rag` ou `Invoke-RestMethod` |
| API non redémarrée après une ingestion ou un changement de seuil | L'API répond avec l'ancien index ou l'ancien seuil | L'index et `.env` sont lus au démarrage |
| `MOTS_MAX` laissé à 400 après le T4 | Résultats de T5 à T8 différents de la référence | Remettre 150, `python -m rag.ingest --vider` |
| Fichier piégé laissé dans le corpus | Réponses incohérentes, index à 142 | Étape 3 du T8 |
| Variable `RAG_NETTOYER` ou `LLM_MODEL` oubliée dans la session | Comportement différent de `.env` | `Remove-Item Env:NOM`, ou ouvrir un nouveau terminal |
| Lecture d'un score en absolu | « 0,71 donc la question est dans le cours » | Comparer avec `score_top_min_in` |
| Seuil réglé pour écarter le hors sujet | Vraies questions refusées, `llm_appele : False` | Question Q3 |
| `\u0027` pris pour une erreur dans la sortie `-Brut` | Apostrophes écrites `\u0027` | Affichage de PowerShell 5.1, sans conséquence |
| Ancienne version de `ui\rag_app.py` | Pas d'onglets Interroger et Corpus | `Select-String -Path ui\rag_app.py -Pattern "st.tabs"`, puis `TP7_mise_a_jour_interfaces.zip` |

## 6. Extension FAISS : solution de référence

Fichiers de la solution : `index_faiss.py` (à placer dans `rag\`) et `test_rag_faiss.py` (à placer dans `tests\`). Ils ne sont pas dans ces archives : ils restent dans le paquet d'origine du TP7. Installation : `pip install faiss-cpu`.

Principe : une classe `FaissCollection` qui offre les mêmes méthodes que la collection ChromaDB (`upsert`, `query`, `delete`, `get`, `count`), de sorte que `ingerer(col=...)` et `Retriever(col=...)` fonctionnent sans modification. FAISS ne stocke que des vecteurs : identifiants, textes et métadonnées sont tenus dans un fichier `meta.json`, à garder synchronisé avec `vecteurs.npy`.

```powershell
pip install faiss-cpu
pytest -q tests\test_rag_faiss.py
```

Résultats mesurés (L, faiss 1.16.1) : **4 passed** ; avec la suite du TP, **19 passed** au total. Sur le corpus du kit, l'index FAISS donne exactement les mêmes mesures que ChromaDB : 139 chunks, `rappel@k` 1,0, `score_top_min_in` 0,59, `score_top_max_out` 0,74.

Ce que l'étudiant doit avoir compris, et qui vaut le point de bonus :

| Point | Attendu |
|---|---|
| Métadonnées | Absentes de FAISS : à stocker et à filtrer soi-même |
| Filtre `where` | Appliqué avant la recherche, sur la liste des métadonnées |
| Suppression | Pas de suppression par métadonnée : on reconstruit les listes sans les éléments retirés |
| `upsert` | Retirer les anciens identifiants, puis ajouter |
| Similarité | `IndexFlatIP` (produit scalaire) sur des vecteurs normalisés donne le cosinus ; on renvoie `1 - score` pour garder la convention de distance |
| Persistance | Deux fichiers à garder cohérents, là où ChromaDB gère tout |

Limite de la solution de référence : l'index est reconstruit à chaque requête, ce qui convient à quelques centaines de chunks et pas à des millions. Un étudiant qui le remarque et propose de garder l'index en mémoire a compris l'essentiel.

## 7. À vérifier avant diffusion

- Rejouer les contrôles T1, T6 (question dans le corpus), T7 (pipeline complet) et T8 avec Ollama, et remplir les cases « À relever ». Ce sont les seules valeurs que ce corrigé ne donne pas.
- Si vous ajoutez vos énoncés des TP1 à TP6 au corpus du kit, toutes les valeurs de la section 2 changent : refaites `python -m rag.ingest` et `python -m rag.eval --recherche`, et mettez le tableau à jour.
- Le jeu `data\eval\questions.jsonl` porte sur les deux documents du kit. Il remplace le jeu présenté dans le support (section 5.2) et dans l'annexe D de la présentation, qui portait sur les énoncés TP1 à TP6.
- L'extension FAISS a été testée sous Linux seulement.
