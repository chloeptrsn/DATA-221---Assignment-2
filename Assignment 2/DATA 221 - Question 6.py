import pandas as pd

def RiskLevelInPop(RiskLevel):
    if RiskLevel >= 0.50:
        return "HighCrime"

    else:
        return "LowCrime"

data_frame = pd.read_csv("crime.csv")

data_frame["risk"] = data_frame["ViolentCrimesPerPop"].apply(RiskLevelInPop)

unemployment_average = data_frame.groupby("risk")["PctUnemployed"].mean()

print(f"High Crime: {unemployment_average.get("HighCrime", 0):.2f}%")
print(f"Low Crime: {unemployment_average.get("LowCrime", 0):.2f}%")

