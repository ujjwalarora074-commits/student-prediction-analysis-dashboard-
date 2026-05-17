import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, mean_squared_error
import joblib
import warnings
warnings.filterwarnings("ignore")
# Import important libraries.
def train_and_evaluate():
    print("Loading dataset...")
    df = pd.read_csv('dataset.csv')
    
    print("Preprocessing data...")
    # 1. Handle missing values
    if df['Study_Hours'].isnull().sum() > 0:
        df['Study_Hours'] = df['Study_Hours'].fillna(df['Study_Hours'].median())
    
    # Drop Student_ID as it has no predictive power
    df_processed = df.drop('Student_ID', axis=1).copy()
    
    # 2. Encode categorical data
    label_encoder_gender = LabelEncoder()
    df_processed['Gender'] = label_encoder_gender.fit_transform(df_processed['Gender'])
    
    label_encoder_perf = LabelEncoder()
    # E.g., 'Fail' -> 0, 'Pass' -> 1
    df_processed['Performance'] = label_encoder_perf.fit_transform(df_processed['Performance'])
    
    # Split independent and target variable
    X = df_processed.drop(['Performance'], axis=1)
    y = df_processed['Performance']
    feature_names = X.columns
    
    # 3. Feature Scaling (Standardization)
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    
    # 4. Train-test split (80-20)
    X_train, X_test, y_train, y_test = train_test_split(X_scaled, y, test_size=0.2, random_state=42)
    
    print("Training models...")
    # 5. Machine Learning Models (Using Logistic Reg instead of Linear as it's classification)
    models = {
        'Logistic Regression': LogisticRegression(),
        'Decision Tree': DecisionTreeClassifier(random_state=42),
        'Random Forest': RandomForestClassifier(n_estimators=100, random_state=42)
    }
    
    best_model_name = ""
    best_accuracy = 0
    best_model = None
    
    print("\nEvaluation Metrics:")
    for name, model in models.items():
        model.fit(X_train, y_train)
        y_pred = model.predict(X_test)
        
        acc = accuracy_score(y_test, y_pred)
        cm = confusion_matrix(y_test, y_pred)
        
        print(f"--- {name} ---")
        print(f"Accuracy: {acc:.4f}")
        print(f"Confusion Matrix:\n{cm}")
        
        # We only really have MSE for continuous variables, but we can compute it for binary if requested
        mse = mean_squared_error(y_test, y_pred)
        print(f"Mean Squared Error: {mse:.4f}")
        
        if acc > best_accuracy:
            best_accuracy = acc
            best_model_name = name
            best_model = model

    print("\n------------------------------------------------")
    print(f"Best Model Selected: {best_model_name} (Accuracy: {best_accuracy:.4f})")
    print("------------------------------------------------")
    
    # Save the best model and scaler
    joblib.dump(best_model, 'best_model.pkl')
    joblib.dump(scaler, 'scaler.pkl')
    print("Best model and scaler saved successfully as artifacts.")
    
    # Save feature names list
    joblib.dump(list(feature_names), 'feature_names.pkl')
    
    # Target mapping for interpreting output later
    target_mapping = dict(zip(label_encoder_perf.transform(label_encoder_perf.classes_), label_encoder_perf.classes_))
    joblib.dump(target_mapping, 'target_mapping.pkl')

    # Extra Feature: Feature Importances
    if hasattr(best_model, 'feature_importances_'):
        importances = best_model.feature_importances_
    else:
        # If Logistic Regression won, use coefficients as proxy for importance
        importances = np.abs(best_model.coef_[0])

    feature_importance_df = pd.DataFrame({'Feature': feature_names, 'Importance': importances})
    feature_importance_df = feature_importance_df.sort_values(by='Importance', ascending=False)
    feature_importance_df.to_csv('feature_importances.csv', index=False)
    print("Feature importances saved to 'feature_importances.csv'")

if __name__ == "__main__":
    train_and_evaluate()
