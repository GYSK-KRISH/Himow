import requests


USERNAME = "GYSK-KRISH"

url = f"https://hackatimehackclub.com/api/v1/users/{USERNAME}/stats"

response = requests.get(url)
print("STATUS" , response.status_code)
print("RESPONSE" )
print(response.text)