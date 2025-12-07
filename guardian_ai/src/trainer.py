import mlflow
import mlflow.xgboost
import xgboost as xgb
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score, roc_auc_score
import yaml
import logging
import joblib
from src.data_pipeline import DataPipeline

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class Trainer:
    def __init__(self, config_path: str = "config/config.yaml"):
        with open(config_path, "r") as f:
            self.config = yaml.safe_load(f)
        
        mlflow.set_tracking_uri(self.config["mlflow"]["tracking_uri"])
        mlflow.set_experiment(self.config["mlflow"]["experiment_name"])
        
        self.pipeline = DataPipeline(config_path)

    def train(self, data_path: str):
        logger.info("Starting training pipeline...")
        
        # 1. Load & Process Data
        df = self.pipeline.load_data(data_path)
        df = self.pipeline.clean_data(df)
        df = self.pipeline.feature_engineering(df)
        
        # Use full dataset for real training
        # df = pd.concat([
        #     df[df["Class"] == 1],
        #     df[df["Class"] == 0].sample(n=5000, random_state=42)
        # ])
        
        X = df.drop("Class", axis=1)
        y = df["Class"]
        
        # Split
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=self.config["data"]["test_size"], random_state=42
        )
        
        # Fit Pipeline
        self.pipeline.fit(X_train)
        X_train_transformed = self.pipeline.transform(X_train)
        X_test_transformed = self.pipeline.transform(X_test)
        
        # 2. Train Model with MLflow
        with mlflow.start_run():
            params = self.config["model"]["params"]
            mlflow.log_params(params)
            
            model = xgb.XGBClassifier(**params)
            model.fit(X_train_transformed, y_train)
            
            # 3. Evaluate
            preds = model.predict(X_test_transformed)
            probs = model.predict_proba(X_test_transformed)[:, 1]
            
            metrics = {
                "accuracy": accuracy_score(y_test, preds),
                "precision": precision_score(y_test, preds),
                "recall": recall_score(y_test, preds),
                "auc": roc_auc_score(y_test, probs)
            }
            
            mlflow.log_metrics(metrics)
            logger.info(f"Training finished. Metrics: {metrics}")
            
            # 4. Save Artifacts
            mlflow.xgboost.log_model(model, "model")
            self.pipeline.save_pipeline("models/preprocessor.pkl")
            joblib.dump(model, "models/fraud_classifier.pkl")

if __name__ == "__main__":
    trainer = Trainer()
    trainer.train("data/raw/creditcard.csv")
