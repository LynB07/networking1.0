# HTTP Directory & Endpoint Enumerator (also known as directory brute-forcing or web content discovery).
import requests
# api-endpoint
URL="https://nominatim.openstreetmap.org/search"
HEADERS = {"User-Agent": "Python-Learning-Script/1.0"}
location="delhi technological university"
# make address and location converted to url using params
PARAMS = {'q':location,"format":"json"}
# sending get request and saving the response as a response object
r=requests.get(url=URL ,params=PARAMS,headers=HEADERS, timeout=5)
print(r.url)
# extracting data in json format
data=r.json()

# Nominatim returns a list directly, using 'lat', 'lon', and 'display_name'
if data:
    latitude = data[0]["lat"]
    longitude = data[0]["lon"]
    formatted_address = data[0]["display_name"]

    print(f"Latitude: {latitude}\nLongitude: {longitude}\nFormatted Address: {formatted_address}")
else:
    print("No matching location found.")