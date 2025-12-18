# main.py
from train import run_training
from data_loader import DataLoader
from features import build_feature_set
import pandas as pd
import joblib

def main():
    # 1. Train Model
    model = run_training()
    
    # 2. Load Predict Data
    loader = DataLoader()
    raw = loader.get_all_data()
    
    # 3. Build features for the 'predict' table
    print("Generating scores for loan_outcomes_predict...")
    predict_feats = build_feature_set(raw['predict'], raw['gps'], raw['events'], raw['features'])
    
    X_predict = predict_feats.drop(columns=['user_id', 'application_at'])
    scores = model.predict_proba(X_predict)[:, 1]
    
    # 4. Save to CSV
    output = pd.DataFrame({
        'user_id': raw['predict']['user_id'],
        'application_at': raw['predict']['application_at'],
        'prediction': scores
    })
    
    output.to_csv('prediction.csv', index=False)
    print("Done! prediction.csv created.")

if __name__ == "__main__":
    main()