import numpy as np

class DigitalTwinModel:

    def __init__(self):
        self.history = []

    def update_state(self, data):
        self.history.append(data)
        if len(self.history) > 100:
            self.history.pop(0)

    def calculate_tes(self, d):
        pH_score = max(0, 30 - abs(7.2 - d["pH"]) * 15)
        turb_score = max(0, 30 - d["turbidity"] * 3)
        chl_score = max(0, 25 - abs(1.8 - d["chlorine"]) * 10)
        pres_score = max(0, 15 - abs(4.2 - d["pressure"]) * 5)

        return round(pH_score + turb_score + chl_score + pres_score, 2)

    def chemical_recommendation(self, d):
        if d["pH"] < 6.8:
            return "increase_base_dosing"
        elif d["pH"] > 7.8:
            return "increase_acid_dosing"
        elif d["chlorine"] < 1.0:
            return "increase_chlorine"
        elif d["chlorine"] > 2.5:
            return "decrease_chlorine"
        return "nominal"
