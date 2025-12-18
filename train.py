# train.py
import joblib
from xgboost import XGBClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import roc_auc_score
from data_loader import DataLoader
from features import build_feature_set

def run_training():
    loader = DataLoader()
    raw = loader.get_all_data()
    
    print("Building features for training...")
    df = build_feature_set(raw['train'], raw['gps'], raw['events'], raw['features'])
    df['target'] = raw['train']['is_repaid'].astype(int)
    
    X = df.drop(columns=['user_id', 'application_at', 'target'])
    y = df['target']
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    model = XGBClassifier(n_estimators=100, max_depth=4, learning_rate=0.1)
    model.fit(X_train, y_train)
    
    preds = model.predict_proba(X_test)[:, 1]
    print(f"Training Complete. ROC-AUC: {roc_auc_score(y_test, preds):.4f}")
    
    # Save model for the API to use
    joblib.dump(model, 'loan_model.pkl')
    return model

if __name__ == "__main__":
    run_training()