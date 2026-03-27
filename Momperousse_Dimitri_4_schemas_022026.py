from pydantic import BaseModel, Field
from typing import Literal


# --------------------------------------------------
# Schéma d'entrée utilisateur
# --------------------------------------------------

class EnergyInput(BaseModel):

    # numériques
    PropertyGFATotal: float = Field(..., gt=1)
    NumberofFloors: int = Field(..., ge=1)
    PropertyGFAParking: float = Field(..., ge=0)
    ParkingRatio: float = Field(..., ge=0, le=1)
    YearBuilt: int = Field(..., ge=1800, le=2025)
    NumberofBuildings: int = Field(..., ge=1)

    # catégorielles
    BuildingType: str
    PrimaryPropertyType: str
    IsMultiUse: int


# --------------------------------------------------
# Schéma de sortie API
# --------------------------------------------------

class EnergyPredictionOutput(BaseModel):
    predicted_site_energy_use_kbtu: float
    unit: Literal["kBtu"]
    message: str