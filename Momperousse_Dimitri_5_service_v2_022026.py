import pandas as pd
import numpy as np
import bentoml
from schemas import EnergyInput, EnergyPredictionOutput


# 🔥 BON modèle (API)
model_ref = bentoml.sklearn.get("energy_consumption_model_api:latest")
model = model_ref.load_model()


@bentoml.service(name="energy_consumption_service")
class EnergyConsumptionService:

    @bentoml.api
    def predict(self, input_data: EnergyInput) -> EnergyPredictionOutput:
        """
        Prédit la consommation énergétique d'un bâtiment
        """

        # DataFrame attendu par le pipeline API
        data = pd.DataFrame([{
            "PropertyGFATotal": input_data.PropertyGFATotal,
            "NumberofFloors": input_data.NumberofFloors,
            "PropertyGFAParking": input_data.PropertyGFAParking,
            "ParkingRatio": input_data.ParkingRatio,
            "YearBuilt": input_data.YearBuilt,
            "NumberofBuildings": input_data.NumberofBuildings,
            "BuildingType": input_data.BuildingType,
            "PrimaryPropertyType": input_data.PrimaryPropertyType,
            "IsMultiUse": input_data.IsMultiUse
        }])

        # 🔥 prédiction (log)
        prediction_log = float(model.predict(data)[0])

        # 🔥 conversion réelle
        prediction_real = np.expm1(prediction_log)

        return EnergyPredictionOutput(
            predicted_site_energy_use_kbtu=prediction_real,
            unit="kBtu",
            message="Prédiction réalisée avec succès"
        )