import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import pickle

data = pd.read_csv("../data/health_data.csv")

X = data[['age', 'bmi', 'glucose', 'bp', 'activity']]
y = data['diabetes']

model = RandomForestClassifier()
model.fit(X, y)

pickle.dump(model, open("health_model.pkl", "wb"))

print("Model trained successfully")