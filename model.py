import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
import joblib

def train_model():
    # Load dataset
    data = pd.read_csv('./data/TARP.csv')
    data = data.dropna()
    data.rename(columns={" Soil Humidity": "Soil Humidity"}, inplace=True)
    data['Status'] = data['Status'].map({'ON': 1, 'OFF': 0})
    data = data.fillna(data.median())

    # Outlier removal
    Q1 = data.quantile(0.25)
    Q3 = data.quantile(0.75)
    IQR = Q3 - Q1
    outliers = ((data < (Q1 - 1.5 * IQR)) | (data > (Q3 + 1.5 * IQR)))
    data_cleaned = data[~outliers.any(axis=1)]

    # Manual filtering
    data_cleaned = data_cleaned[
        (data_cleaned['rainfall'] <= 200) &
        (data_cleaned['ph'] <= 8.0) &
        (data_cleaned['ph'] >= 5.0) &
        (data_cleaned['Wind gust (Km/h)'] <= 100) &
        (data_cleaned['Wind speed (Km/h)'] <= 20)
    ]

    # Feature engineering
    data_cleaned['temp_pressure_interaction'] = data_cleaned['Air temperature (C)'] * data_cleaned['Pressure (KPa)']
    data_cleaned['k_n_ratio'] = data_cleaned['K'] / (data_cleaned['N'] + 1e-5)

    # Select only 6 features for training
    features = data_cleaned[['Air temperature (C)', 'Wind speed (Km/h)', 'Pressure (KPa)', 'K', 'temp_pressure_interaction', 'k_n_ratio']]
    target = data_cleaned['N']

    # Scaling only relevant features
    scaler = StandardScaler()
    features_scaled = scaler.fit_transform(features)

    # Splitting data
    X_train, X_test, y_train, y_test = train_test_split(features_scaled, target, test_size=0.2, random_state=42)

    # Model training
    model_rf = RandomForestRegressor(n_estimators=100, max_depth=15, random_state=42, n_jobs=-1)
    model_rf.fit(X_train, y_train)

    # Save model and scaler
    joblib.dump(model_rf, './model_rf.pkl')
    joblib.dump(scaler, './scaler.pkl')
    return model_rf

if __name__ == "__main__":
    print("Training the model...")
    train_model()
    print("Model training completed and saved.")
