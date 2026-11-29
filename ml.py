import os
import mysql.connector
import pandas as pd
from dotenv import load_dotenv
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.neighbors import KNeighborsClassifier
load_dotenv()
DB_CONFIG = {"host": os.environ.get("DB_HOST", "localhost"), "user": os.environ.get("DB_USER", "root"), "password": os.environ.get("DB_PASSWORD", ""), "database": os.environ.get("DB_NAME", "career_vista")}
conn = mysql.connector.connect(**DB_CONFIG)
query = "SELECT age, passion, stream, hobby1, hobby2, location, career FROM sample"
df = pd.read_sql(query, conn)
conn.close()
print("Data Loaded. Shape:", df.shape)
encoders = {}
for col in ["passion", "stream", "hobby1", "hobby2", "location", "career"]:
    le = LabelEncoder()
    df[col] = le.fit_transform(df[col])
    encoders[col] = le
X = df[["age", "passion", "stream", "hobby1", "hobby2", "location"]]
y = df["career"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = KNeighborsClassifier(n_neighbors=3)
model.fit(X_train, y_train)
print("Model Trained. Accuracy:", model.score(X_test, y_test))
def predict_career(model, encoders, age, passion, stream, hobby1, hobby2, location):
    passion_enc = encoders["passion"].transform([passion])[0]
    stream_enc = encoders["stream"].transform([stream])[0]
    hobby1_enc = encoders["hobby1"].transform([hobby1])[0]
    hobby2_enc = encoders["hobby2"].transform([hobby2])[0]
    location_enc = encoders["location"].transform([location])[0]
    X_new = [[age, passion_enc, stream_enc, hobby1_enc, hobby2_enc, location_enc]]
    pred = model.predict(X_new)[0]
    return encoders["career"].inverse_transform([pred])[0]
try:
    test1 = predict_career(model, encoders, 17, "Technology", "Science", "Coding", "Robotics", "Bangalore")
    print("Prediction 1:", test1)
    test2 = predict_career(model, encoders, 18, "Business", "Commerce", "Reading", "Finance", "Delhi")
    print("Prediction 2:", test2)
except Exception as e:
    print("Prediction error:", e)
