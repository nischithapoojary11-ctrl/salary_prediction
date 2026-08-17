import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestRegressor
import pickle

# Load dataset
df = pd.read_csv("salary_prediction_data.csv")

# Clean text
for col in df.columns:
    df[col] = df[col].astype(str).str.replace("’", "'", regex=False).str.strip()

# Encoders
le_education = LabelEncoder()
le_job = LabelEncoder()
le_gender = LabelEncoder()
le_location = LabelEncoder()

# Encode categorical columns
df["Education"] = le_education.fit_transform(df["Education"])
df["Job_Title"] = le_job.fit_transform(df["Job_Title"])
df["Gender"] = le_gender.fit_transform(df["Gender"])
df["Location"] = le_location.fit_transform(df["Location"])

# Features & target
X = df[["Education", "Experience", "Location", "Job_Title", "Age", "Gender"]]
y = df["Salary"]

# Train model
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Save model + encoders
pickle.dump(model, open("salary_model.pkl", "wb"))
pickle.dump(le_education, open("education_encoder.pkl", "wb"))
pickle.dump(le_job, open("job_encoder.pkl", "wb"))
pickle.dump(le_gender, open("gender_encoder.pkl", "wb"))
pickle.dump(le_location, open("location_encoder.pkl", "wb"))

print("✅ Model trained successfully!")