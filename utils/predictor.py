import pickle

model = pickle.load(open("model/health_model.pkl", "rb"))

def predict_risk(values):
    return model.predict([values])[0]