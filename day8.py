import requests
url="https://httpbin.org/post"
payload={"username":"lyn","role":"recon_lab"}
response=requests.post(url,data=payload,timeout=5)
print("status code:",response.status_code)
print("Server received form data:", response.json()["form"])