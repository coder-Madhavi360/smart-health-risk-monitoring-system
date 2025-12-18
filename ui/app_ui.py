import tkinter as tk
from utils.predictor import predict_risk
from utils.recommendations import get_recommendation

def check_risk():
    values = [
        int(age.get()),
        float(bmi.get()),
        int(glucose.get()),
        int(bp.get()),
        int(activity.get())
    ]
    risk = predict_risk(values)
    result.set(get_recommendation(risk))

app = tk.Tk()
app.title("Smart Health Risk System")

fields = []
labels = ["Age", "BMI", "Glucose", "BP", "Activity (1/0)"]

for label in labels:
    tk.Label(app, text=label).pack()
    entry = tk.Entry(app)
    entry.pack()
    fields.append(entry)

age, bmi, glucose, bp, activity = fields

tk.Button(app, text="Check Risk", command=check_risk).pack()
result = tk.StringVar()
tk.Label(app, textvariable=result).pack()

app.mainloop()