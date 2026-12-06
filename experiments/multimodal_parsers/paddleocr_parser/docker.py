import requests

url = "http://127.0.0.1:8080/v1"
data = {"image": "pocs/paddleocr_parser/example_1.pdf"}
response = requests.post(url, json=data)
print(response.json())