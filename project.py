import json
import requests

def main():
    print("== Weather Forecast & Travel Packing Assistant ==")
    API_KEY = "45f4b48b203d3c68d06deaf2cfcde31c"
    city = input("Where are you traveling to? Let's get this planning started! ")

    temp = fetch_weather(city, API_KEY)
    if temp is not None:
        rules = load_rules("rules.json")
        if rules:
            print(f"\nCurrent Temperature in {city.capitalize()}: {temp}°C")
            print(f"\n{'Item Description':<30} | {'Category':<15}")
            print("-" * 61)

            category = get_temperature_category(temp)
            print_packing_list(rules, category)

def fetch_weather(city_name, api_key):
    url = "http://api.openweathermap.org/data/2.5/weather"
    params = {"q": city_name, "appid": api_key, "units": "metric"}
    response = requests.get(url, params=params)
    if response.status_code == 200:
        data = response.json()
        return data["main"]["temp"]
    else:
        print("Invalid location")
        return None

def load_rules(filepath):
    try:
        with open(filepath, "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        print("Error reading rules file.")
        return None

def get_temperature_category(temp):
    if temp <= 10:
        return "cold"
    elif 11 <= temp <= 22:
        return "moderate"
    else:
        return "hot"

def print_packing_list(rules, category):
    for item in rules["temperature_rules"][category]["items"]:
        print(f"{item:<30} | {'Weather Gear':<15}")
    for item in rules["universal_essentials"]:
        print(f"{item:<30} | {'Essential':<15}")

if __name__ == "__main__":
    main()
