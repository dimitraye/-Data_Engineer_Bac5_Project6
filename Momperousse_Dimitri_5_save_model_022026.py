import bentoml
import joblib
from pathlib import Path

# Chemin vers ton modèle entraîné (Partie 1)
MODEL_PATH = Path(
    r"E:\formation\Data_Engineer_Bac_5\Projet_6\Mission\Partie_1\best_energy_model.pkl"
)

# Chargement du modèle
model = joblib.load(MODEL_PATH)

# Sauvegarde dans BentoML
bento_model = bentoml.sklearn.save_model(
    name="energy_consumption_model",
    model=model,
    metadata={
        "project": "Seattle Energy Consumption",
        "target": "LogSiteEnergyUse",
        "author": "Dimitri",
        "model_type": "RandomForestRegressor"
    }
)

print("✅ Modèle sauvegardé dans BentoML !")
print(f"📦 Model tag : {bento_model.tag}")
