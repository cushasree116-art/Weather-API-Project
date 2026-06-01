import requests

print("=" * 50)
print("      WEATHER API INTEGRATION PROJECT")
print("=" * 50)

search_history = []

while True:
    print("\nMENU")
    print("1. Search Weather")
    print("2. View Search History")
    print("3. Exit")

    choice = input("\nEnter your choice (1-3): ")

    if choice == "1":
        city = input("\nEnter City Name: ")

        url = f"https://wttr.in/{city}?format=j1"

        try:
            response = requests.get(url)

            if response.status_code == 200:

                data = response.json()

                current = data["current_condition"][0]

                temperature = current["temp_C"]
                feels_like = current["FeelsLikeC"]
                humidity = current["humidity"]
                pressure = current["pressure"]
                visibility = current["visibility"]
                wind_speed = current["windspeedKmph"]
                weather = current["weatherDesc"][0]["value"]

                print("\n" + "=" * 40)
                print(" WEATHER REPORT ")
                print("=" * 40)

                print(f"City            : {city}")
                print(f"Temperature     : {temperature} °C")
                print(f"Feels Like      : {feels_like} °C")
                print(f"Humidity        : {humidity}%")
                print(f"Pressure        : {pressure} mb")
                print(f"Visibility      : {visibility} km")
                print(f"Wind Speed      : {wind_speed} km/h")
                print(f"Condition       : {weather}")

                print("=" * 40)

                search_history.append(city)

            else:
                print("Unable to fetch weather data.")

        except Exception as e:
            print("Error:", e)

    elif choice == "2":

        print("\nSEARCH HISTORY")

        if len(search_history) == 0:
            print("No searches available.")

        else:
            for i, city in enumerate(search_history, start=1):
                print(f"{i}. {city}")

    elif choice == "3":
        print("\nThank You For Using Weather App")
        break

    else:
        print("Invalid Choice. Please Try Again.")