
"""Raccord entre l'API FastAPI et le modèle de sentiment du TP6."""

from typing import Any

from sentiment_app.predict import charger_modele
from sentiment_app.predict import predict as _predict

SEUIL_ABSTENTION = 0.60


class SentimentClassifier:
    """Classifieur utilisé par l'API et la commande sentiment."""

    def __init__(self) -> None:
        """Charge le modèle une seule fois."""
        self.modele = charger_modele()
        self.model_name = "tfidf-logreg (TP2, models/sentiment.joblib)"

    def predict(self, text: str) -> dict[str, Any]:
        """Analyse un avis et applique le seuil d'abstention."""
        if not isinstance(text, str) or not text.strip():
            raise ValueError("Le texte ne doit pas être vide.")

        resultat = _predict(text, self.modele)

        label = str(resultat["label"]).upper()
        score = float(resultat["score"])

        if score < SEUIL_ABSTENTION:
            label = "INDETERMINE"

        return {
            "label": label,
            "score": round(score, 4),
            "text": text,
        }


def load_model() -> SentimentClassifier:
    """Crée et retourne un classifieur prêt à être utilisé."""
    return SentimentClassifier()
