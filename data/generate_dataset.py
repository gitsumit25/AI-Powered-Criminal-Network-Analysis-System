import pandas as pd
import random
from datetime import datetime, timedelta
from pathlib import Path

random.seed(42)

people = [f"Person_{i}" for i in range(1, 51)]
phones = [f"Phone_{i}" for i in range(1, 31)]
vehicles = [f"Vehicle_{i}" for i in range(1, 21)]

locations = [
    "Ghaziabad",
    "Delhi",
    "Noida",
    "Meerut",
    "Lucknow",
    "Agra",
    "Kanpur"
]

crime_types = [
    "Theft",
    "Fraud",
    "Cybercrime",
    "Robbery",
    "Extortion"
]

rows = []

start_date = datetime(2025, 1, 1)

for case_id in range(1, 101):

    person = random.choice(people)
    phone = random.choice(phones)
    vehicle = random.choice(vehicles)
    location = random.choice(locations)
    crime = random.choice(crime_types)
    associated_person = random.choice(people)

    date = start_date + timedelta(
        days=random.randint(0, 500)
    )

    rows.append({
        "Case_ID": f"Case_{case_id}",
        "Person": person,
        "Phone": phone,
        "Vehicle": vehicle,
        "Location": location,
        "Crime_Type": crime,
        "Date": date.strftime("%Y-%m-%d"),
        "Associated_Person": associated_person
    })

# Convert the list into a DataFrame
df = pd.DataFrame(rows)

# Save the dataset
output_file = Path(__file__).parent / "raw" / "crime_data.csv"

df.to_csv(output_file, index=False)

print("Dataset created successfully!")
print(f"Total records: {len(df)}")
print(f"Saved to: {output_file}")
print()
print(df.head())