def investigate_person(df, person_name):

    person_data = df[
        df["Person"].str.lower()
        == person_name.strip().lower()
    ]

    if person_data.empty:
        return None

    result = {
        "Person": person_data["Person"].iloc[0],
        "Phones": person_data["Phone"].unique().tolist(),
        "Vehicles": person_data["Vehicle"].unique().tolist(),
        "Cases": person_data["Case_ID"].unique().tolist(),
        "Locations": person_data["Location"].unique().tolist(),
        "Associated_People": (
            person_data["Associated_Person"]
            .unique()
            .tolist()
        )
    }

    return result