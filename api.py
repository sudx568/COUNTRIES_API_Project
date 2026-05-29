import requests
country = input("Enter country name: ")
url = f"https://restcountries.com/v3.1/name/{country}"
try:

    response = requests.get(url)

    data = response.json()

    print("\nCountry Name:", data[0]['name']['common'])
    print("Capital:", data[0]['capital'][0])
    print("Region:", data[0]['region'])
    print("Population:", data[0]['population'])

except:
    print("Error fetching data")