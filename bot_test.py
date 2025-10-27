import requests

response = requests.get("https://api.github.com")
print("Statuscode:", response.status_code)
