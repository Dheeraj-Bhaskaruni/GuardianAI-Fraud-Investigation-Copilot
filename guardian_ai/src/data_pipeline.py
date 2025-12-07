import pandas as pd
import numpy as np
from typing import Tuple, Dict, Any
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
import joblib
import yaml
import logging

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class DataPipeline:
    def __init__(self, config_path: str = "config/config.yaml"):
        with open(config_path, "r") as f:
            self.config = yaml.safe_load(f)
        
        self.preprocessor = None
        # The Kaggle dataset has 'Time', 'Amount', and 'V1'...'V28'
        self.numerical_features = ["Time", "Amount"] + [f"V{i}" for i in range(1, 29)]
        self.categorical_features = [] # No categorical features in this dataset

    def load_data(self, path: str) -> pd.DataFrame:
        """Loads data from CSV or Parquet."""
        logger.info(f"Loading data from {path}")
        return pd.read_csv(path)

    def clean_data(self, df: pd.DataFrame) -> pd.DataFrame:
        """Basic cleaning steps."""
        df = df.dropna()
        return df

    def feature_engineering(self, df: pd.DataFrame) -> pd.DataFrame:
        """Custom feature engineering."""
        # Dataset is already highly processed (PCA)
        # We can normalize 'Time' and 'Amount'
        return df

    def build_pipeline(self):
        """Defines the sklearn transformation pipeline."""
        numerical_transformer = StandardScaler()
        
        # Simple pipeline since we only have numerical features now
        self.preprocessor = ColumnTransformer(
            transformers=[
                ("num", numerical_transformer, self.numerical_features),
            ],
            verbose_feature_names_out=False
        )
        # Create a full pipeline that includes the preprocessor
        # We return just the preprocessor here as the model is handled separately in Trainer
        # but in a real sklearn pipeline, you'd put the model here too.

    def fit(self, df: pd.DataFrame):
        """Fits the preprocessor to the data."""
        logger.info("Fitting data pipeline...")
        self.build_pipeline()
        self.preprocessor.fit(df)

    def transform(self, df: pd.DataFrame) -> np.ndarray:
        """Transforms data for the model."""
        if not self.preprocessor:
            raise ValueError("Pipeline not fit yet.")
        return self.preprocessor.transform(df)

    def save_pipeline(self, path: str = "models/preprocessor.pkl"):
        joblib.dump(self.preprocessor, path)
        logger.info(f"Pipeline saved to {path}")

    def load_pipeline(self, path: str = "models/preprocessor.pkl"):
        self.preprocessor = joblib.load(path)
        logger.info(f"Pipeline loaded from {path}")

if __name__ == "__main__":
    # Example usage
    pipeline = DataPipeline()
    # df = pipeline.load_data("data/raw/transactions.csv")
    # pipeline.fit(df)
    # pipeline.save_pipeline()
