# api.py
import joblib
import pandas as pd
from features import build_feature_set
from data_loader import DataLoader


class BranchLoanAPI:
    def __init__(self, model_path='loan_model.pkl'):
        self.model = joblib.load(model_path)
        self.loader = DataLoader()

        # Lazy-loaded tables (avoid blocking DB reads on startup)
        self._gps = None
        self._events = None
        self._features = None

    def _load_tables_once(self):
        """Load tables only once (hot-cache behavior)."""
        if self._gps is None:
            self._gps = self.loader.load_table("gps")
        if self._events is None:
            self._events = self.loader.load_table("events")
        if self._features is None:
            self._features = self.loader.load_table("features")

    def get_prediction(self, user_id, application_at):
        """
        Callable entry point for other systems.
        """
        # Ensure data is loaded
        self._load_tables_once()

        # Single-row input
        query_df = pd.DataFrame(
            [{"user_id": user_id, "application_at": application_at}]
        )

        # Feature engineering (same as training)
        features_df = build_feature_set(
            query_df,
            self._gps,
            self._events,
            self._features
        )

        # Drop non-feature columns
        X = features_df.drop(columns=["user_id", "application_at"])

        prob = self.model.predict_proba(X)[0, 1]

        return {
            "user_id": user_id,
            "repayment_probability": float(prob)
        }
