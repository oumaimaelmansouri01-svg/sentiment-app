
"""Chargement du modèle et prédiction de sentiment."""

import os
import sys
from functools import lru_cache
from pathlib import Path

import joblib

RACINE = Path(__file__).resolve().parents[1]
MODELE = RACINE / "models" / "sentiment.joblib"


def chemin_modele() -> Path:
    """Retourne le chemin du modèle, configurable par variable d'environnement."""
    return Path(os.environ.get("SENTIMENT_MODELE") or MODELE)


@lru_cache(maxsize=1)
def charger_modele():
    """Charge le modèle entraîné depuis le chemin configuré."""
    chemin = chemin_modele()

    if not chemin.is_file():
        raise FileNotFoundError(
            f"Modèle introuvable : {chemin}. "
            "Lancez python src/train.py pour entraîner le modèle, "
            "ou indiquez son chemin dans la variable SENTIMENT_MODELE."
        )

    return joblib.load(chemin)


def predict(texte: str, modele=None) -> dict:
    """Prédit le sentiment d'un texte."""
    if not isinstance(texte, str) or not texte.strip():
        raise ValueError("Le texte ne doit pas être vide.")

    if modele is None:
        modele = charger_modele()

    label = modele.predict([texte])[0]

    score = 0.0
    if hasattr(modele, "predict_proba"):
        probabilites = modele.predict_proba([texte])[0]
        score = float(max(probabilites))

    return {
        "label": str(label),
        "score": round(score, 4),
        "text": texte,
    }


def main() -> None:
    """Permet de tester une prédiction directement."""
    if len(sys.argv) < 2:
        print('Usage : python src/predict.py "Votre avis"')
        sys.exit(1)

    texte = " ".join(sys.argv[1:])

    try:
        resultat = predict(texte)
        print(resultat)
    except (FileNotFoundError, ValueError) as erreur:
        print(f"Erreur : {erreur}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
