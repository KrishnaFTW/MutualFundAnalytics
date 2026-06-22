import requests
import pandas as pd
import os

scheme_ids = {
    "HDFC_Top100": 125497,
    "SBI_Bluechip": 119551,
    "ICICI_Bluechip": 120503,
    "Nippon_Large_Cap": 118632,
    "Axis_Bluechip": 119092,
    "Kotak_Bluechip": 120841
}

base_dir = os.path.dirname(os.path.abspath(__file__))
save_path = os.path.join(base_dir, "data", "raw")

for name, code in scheme_ids.items():

    url = f"https://api.mfapi.in/mf/{code}"

    response = requests.get(url)

    if response.status_code == 200:

        data = response.json()

        nav_df = pd.DataFrame(data["data"])

        filename = os.path.join(save_path, f"{name}_NAV.csv")

        nav_df.to_csv(filename, index=False)

        print(f"Saved: {filename}")

    else:
        print(f"Failed for {name}")