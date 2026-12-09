"""Explore the MARIS API before writing the download code.

Run cell by cell in Spyder with Shift+Enter.
"""

# %% Imports and base URL
import pandas as pd
import requests

BASE = "https://maris.iaea.org/api"

# %% 1. Sample type lookup table
r = requests.get(f"{BASE}/SampTypeLookup/getAll", timeout=60)
print(r.status_code)
print(r.json())

# %% 2. Some real measurements: Cs-137 in seawater, 1-3 May 1986
params = {
    "sampleTypeId": 1,  # seawater
    "nuclideId": 33,  # Cs-137
    "samplingDateFrom": "1986-05-01",
    "samplingDateTo": "1986-05-03T23:59:59",
}
r = requests.get(
    f"{BASE}/Search/getMeasurementData", params=params, timeout=60
)
data = r.json()

print(type(data), len(data))
first = data[0]
print(
    first["nuSymbol"],
    first["activity"],
    first["unit"],
    first["areaName"],
    first["shapeTypeId"],
)

# %% 3. As a pandas table
df = pd.DataFrame(data)
print(df.shape)
print(df[["sampleId", "shapeTypeId", "activity", "unit", "areaName"]].head(10))

# %% 4. Same query, only shapeTypeId = 1
params["shapeTypeId"] = 1
r = requests.get(
    f"{BASE}/Search/getMeasurementData", params=params, timeout=60
)
print(len(r.json()))
