import numpy as np

def calculate_risk_level(prob):
    if prob > 0.75:
        return "High Risk"
    elif prob > 0.4:
        return "Medium Risk"
    else:
        return "Low Risk"