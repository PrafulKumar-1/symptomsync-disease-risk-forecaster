import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
from sklearn.preprocessing import LabelEncoder

# Generate synthetic data
data = {
    'Symptom1': ['Fever', 'Cough', 'Fatigue', 'Headache', 'None', 'Fever', 'Cough', 'Fatigue', 'Headache', 'None'],
    'Symptom2': ['Cough', 'Shortness of Breath', 'Body Aches', 'Nausea', 'None', 'Cough', 'Shortness of Breath', 'Body Aches', 'Nausea', 'None'],
    'MedicalHistory': ['Diabetes', 'Heart Disease', 'None', 'Asthma', 'None', 'None', 'Heart Disease', 'None', 'Asthma', 'Diabetes'],
    'Disease': ['Flu', 'COVID-19', 'Flu', 'Allergy', 'Healthy', 'Flu', 'COVID-19', 'Flu', 'Allergy', 'Healthy']
}

df = pd.DataFrame(data)

# Preprocess the data
label_encoder = LabelEncoder()
for column in df.columns:
    df[column] = label_encoder.fit_transform(df[column])

# Separate features and target variable
X = df.drop('Disease', axis=1)
y = df['Disease']

# Split the data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# Train a Random Forest Classifier model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Make predictions on the test set
y_pred = model.predict(X_test)

# Evaluate the model
accuracy = accuracy_score(y_test, y_pred)
print(f"Accuracy: {accuracy}")

print(classification_report(y_test, y_pred))

# Example prediction for a new patient
new_patient = pd.DataFrame({
    'Symptom1': [0], # Fever
    'Symptom2': [1], # Cough
    'MedicalHistory': [2] # None
})

# Make sure the new patient data has the same columns as the training data
new_patient = new_patient.reindex(columns=X.columns, fill_value=0)

prediction = model.predict(new_patient)
print(f"Predicted Disease for new patient: {prediction[0]}")