import requests
import pandas as pd
import os

os.makedirs("data/raw", exist_ok=True)

funds = {
    "hdfc_top100": 125497,
    "sbi_bluechip": 119551,
    "icici_bluechip": 120503,
    "nippon_largecap": 118632,
    "axis_bluechip": 119092,
    "kotak_bluechip": 120841
}

for fund_name, scheme_code in funds.items():

    url = f"https://api.mfapi.in/mf/{scheme_code}"

    try:
        response = requests.get(url)
        data = response.json()

        nav_df = pd.DataFrame(data["data"])

        filename = f"data/raw/{fund_name}_live_nav.csv"

        nav_df.to_csv(filename, index=False)

        print(f"{fund_name} saved successfully")

    except Exception as e:
        print(f"Error fetching {fund_name}: {e}")