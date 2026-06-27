import requests

response = requests.get('https://github.com')
print(f"Success! Status code: {response.status_code}")

