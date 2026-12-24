import pandas as pd
from sklearn.tree import DecisionTreeClassifier
import joblib
from sklearn.preprocessing import LabelEncoder

data = pd.read_csv("dataset.csv")

soil_le = LabelEncoder()
water_le = LabelEncoder()
season_le = LabelEncoder()
crop_le = LabelEncoder()

data["soil"] = soil_le.fit_transform(data["soil"])
data["water"] = water_le.fit_transform(data["water"])
data["season"] = season_le.fit_transform(data["season"])
data["crop"] = crop_le.fit_transform(data["crop"])

X = data[["soil","ph","water","season"]]
y = data["crop"]

model = DecisionTreeClassifier()
model.fit(X,y)

joblib.dump(model,"model.pkl")
joblib.dump(soil_le,"soil.pkl")
joblib.dump(water_le,"water.pkl")
joblib.dump(season_le,"season.pkl")
joblib.dump(crop_le,"crop.pkl")

print("MODEL TRAINED SUCCESSFULLY")