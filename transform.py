import csv
import os

import requests

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")

us_state_2digs = {"AK", "AL", "AR", "AS", "AZ", "CA", "CO", "CT", "DC", "DE", "FL", "GA", "GU", "HI", "IA", "ID", "IL", "IN", "KS", "KY", "LA", "MA", "MD", "ME", "MI", "MN", "MO", "MP", "MS", "MT", "NC", "ND", "NE", "NH", "NJ", "NM", "NV", "NY", "OH", "OK", "OR", "PA", "PR", "RI", "SC", "SD", "TN", "TX", "UM", "UT", "VA", "VI", "VT", "WA", "WI", "WV", "WY"}

city_to_country = {}
with open(os.path.join(BASE_DIR, "worldcities.csv"), 'r', encoding='utf-8') as f:
    city_reader = csv.DictReader(f)
    for city_row in city_reader:
        city_to_country[city_row['city_ascii'].lower()] = city_row['country']


def load_deepseek_key_from_env_file(filename=os.path.join(BASE_DIR, ".env")):
    if os.getenv("DEEPSEEK_API_KEY"):
        return
    try:
        with open(filename, "r", encoding="utf-8") as env_file:
            for line in env_file:
                line = line.strip()
                if line.startswith("DEEPSEEK_API_KEY="):
                    value = line.split("=", 1)[1].strip().strip('"').strip("'")
                    if value:
                        os.environ["DEEPSEEK_API_KEY"] = value
                    break
    except FileNotFoundError:
        pass


load_deepseek_key_from_env_file()

DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")
DEEPSEEK_API_URL = "https://api.deepseek.com/chat/completions"


def guess_country_with_ai(last_name, first_name, city_name, state_value):
    if not DEEPSEEK_API_KEY:
        return "Unknown"

    prompt = f"Return only the country name for this row, give your best shot if uncertain.\nLast: {last_name}\nFirst: {first_name}\nCity: {city_name}\nState: {state_value or 'blank'}"

    try:
        response = requests.post(
            DEEPSEEK_API_URL,
            headers={
                "Authorization": f"Bearer {DEEPSEEK_API_KEY}",
                "Content-Type": "application/json",
            },
            json={
                "model": "deepseek-chat",
                "messages": [
                    {"role": "system", "content": "Return only one country name."},
                    {"role": "user", "content": prompt},
                ],
                "temperature": 0,
            },
            timeout=10,
        )
        response.raise_for_status()
        country = response.json()["choices"][0]["message"]["content"].strip()
        return country or "Unknown"
    except Exception:
        return "Unknown"

# pluganplayifying it

def transform_usm_list(presidents_or_deans, semester, year):
    presidents_or_deans = presidents_or_deans.lower().strip()
    semester = semester.lower().strip()
    year = str(year)
    inputname = os.path.join(DATA_DIR, f"{presidents_or_deans}_{year}_{semester}.csv")
    outputname = os.path.join(DATA_DIR, f"{presidents_or_deans}_{year}_{semester}_+_country.csv")

    os.makedirs(DATA_DIR, exist_ok=True)


    # opening the inputoutputs

    with open(inputname, 'r') as inputcsv, open(outputname, 'w', newline='') as outputcsv:
        reader = csv.reader(inputcsv)
        writer = csv.writer(outputcsv)

        # header transform

        header = next(reader)
        writer.writerow(header + ["Country"])

        # following lines transform

        for row in reader:
            state_column = row[3]
            if state_column in us_state_2digs:
                writer.writerow(row + ["USA"])
            else:
                city_name = row[2].lower()
                country = city_to_country.get(city_name)
                if not country:
                    country = guess_country_with_ai(row[0], row[1], row[2], row[3])
                    print(f"AI guessed: {city_name} → {country}")
                writer.writerow(row + [country])

        # mapping

presidents_or_deans = "presidents"
semester = 'summer'
year = "2025"

transform_usm_list(presidents_or_deans, semester, year)