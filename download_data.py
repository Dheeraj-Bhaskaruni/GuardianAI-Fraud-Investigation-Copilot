import kagglehub
import shutil
import os

def download_data():
    print("Downloading Credit Card Fraud Detection dataset...")
    # Download latest version
    path = kagglehub.dataset_download("mlg-ulb/creditcardfraud")
    
    print("Path to dataset files:", path)
    
    # Move to our data directory
    target_dir = "guardian_ai/data/raw"
    os.makedirs(target_dir, exist_ok=True)
    
    for file in os.listdir(path):
        if file.endswith(".csv"):
            src = os.path.join(path, file)
            dst = os.path.join(target_dir, "creditcard.csv")
            shutil.copy(src, dst)
            print(f"Moved {file} to {dst}")

if __name__ == "__main__":
    download_data()
