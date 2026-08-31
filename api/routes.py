from flask import Blueprint
from utils.data_loader import load_crime_data, load_all_data
from services.investigator import investigate_person
from services.graph_analysis import get_person_network
api = Blueprint("api", __name__)

@api.route("/api")
def home():
    return {
        "project": "ZYPHORA",
        "status": "running" 
    }

#api for the person

@api.route("/investigate/person/<person_name>")
def investigate(person_name):

    df = load_crime_data()

    result = investigate_person(df, person_name)

    if result is None:
        return {
            "error": "Person not found"
        }, 404

    return result

#api for the cases

@api.route("/investigate/case/<case_id>")
def investigate_case(case_id):

    df = load_crime_data()

    case_data = df[
        df["Case_ID"].str.lower()
        == case_id.strip().lower()
    ]

    if case_data.empty:
        return {
            "error": "Case not found"
        }, 404

    result = {
        "Case_ID": case_data["Case_ID"].iloc[0],
        "Crime_Type": case_data["Crime_Type"].unique().tolist(),
        "Date": case_data["Date"].unique().tolist(),
        "People": case_data["Person"].unique().tolist(),
        "Phones": case_data["Phone"].unique().tolist(),
        "Vehicles": case_data["Vehicle"].unique().tolist(),
        "Locations": case_data["Location"].unique().tolist(),
        "Associated_People": (
            case_data["Associated_Person"]
            .unique()
            .tolist()
        )
    }

    return result

#api for the phone

@api.route("/investigate/phone/<phone_id>")
def investigate_phone(phone_id):

    df = load_crime_data()

    phone_data = df[
        df["Phone"].str.lower()
        == phone_id.strip().lower()
    ]

    if phone_data.empty:
        return {
            "error": "Phone not found"
        }, 404

    result = {
        "Phone": phone_data["Phone"].iloc[0],
        "People": phone_data["Person"].unique().tolist(),
        "Vehicles": phone_data["Vehicle"].unique().tolist(),
        "Cases": phone_data["Case_ID"].unique().tolist(),
        "Locations": phone_data["Location"].unique().tolist(),
        "Associated_People": (
            phone_data["Associated_Person"]
            .unique()
            .tolist()
        )
    }

    return result

# api for the vehicle

@api.route("/investigate/vehicle/<vehicle_id>")
def investigate_vehicle(vehicle_id):

    df = load_crime_data()

    vehicle_data = df[
        df["Vehicle"].str.lower()
        == vehicle_id.strip().lower()
    ]

    if vehicle_data.empty:
        return {
            "error": "Vehicle not found"
        }, 404

    result = {
        "Vehicle": vehicle_data["Vehicle"].iloc[0],
        "People": vehicle_data["Person"].unique().tolist(),
        "Phones": vehicle_data["Phone"].unique().tolist(),
        "Cases": vehicle_data["Case_ID"].unique().tolist(),
        "Locations": vehicle_data["Location"].unique().tolist(),
        "Associated_People": (
            vehicle_data["Associated_Person"]
            .unique()
            .tolist()
        )
    }

    return result

#api for the location

@api.route("/investigate/location/<location_name>")
def investigate_location(location_name):

    df = load_crime_data()

    location_data = df[
        df["Location"].str.lower()
        == location_name.strip().lower()
    ]

    if location_data.empty:
        return {
            "error": "Location not found"
        }, 404

    result = {
        "Location": location_data["Location"].iloc[0],
        "People": location_data["Person"].unique().tolist(),
        "Phones": location_data["Phone"].unique().tolist(),
        "Vehicles": location_data["Vehicle"].unique().tolist(),
        "Cases": location_data["Case_ID"].unique().tolist(),
        "Associated_People": (
            location_data["Associated_Person"]
            .unique()
            .tolist()
        )
    }

    return result



@api.route("/network/person/<person_name>")
def person_network(person_name):

    data = load_all_data()

    network = get_person_network(
        data,
        person_name
    )

    if network is None:
        return {
            "error": "Person not found"
        }, 404

    return network

# for dashboard

@api.route("/dashboard")
def dashboard():

    df = load_crime_data()

    total_cases = df["Case_ID"].nunique()

    total_people = df["Person"].nunique()

    total_networks = df["Associated_Person"].nunique()

    # People with relatively high network connectivity
    person_counts = df.groupby("Person").size()

    high_risk = int(
        (person_counts >= 5).sum()
    )

    return {

        "total_cases":
            int(total_cases),

        "criminal_profiles":
            int(total_people),

        "networks_detected":
            int(total_networks),

        "high_risk":
            high_risk

    }