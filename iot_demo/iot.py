import requests
# response = requests.get("https://dekucourage.app.n8n.cloud/webhook-test/7a3ead0f-816f-46b0-82e3-765c5f7273cd")

# print(f"Text response = {response.text}")

# json = response.json()
# print(f"JSON response = {json}")

# for key in json:
#     print(f"Key = {key}")
#     if isinstance(json[key],dict):
#         headers = json[key].get('headers')
#         if headers :
#             print(f"Host = {headers['host']}")

#             print(f"User Agent = {headers['user-agent']}")


# response2 = requests.post("https://dekucourage.app.n8n.cloud/webhook-test/b1e04ac0-1204-407d-ae4f-dcbbb5c0764a")
# print(f"Text1 response = {response2.text}")

# for key2 in json:
#     print(f"Post key = {key2}")


data ={
    "buttton":[
               {"name": "buttton1", "state": True},
               {"name": "button2", "state": False}]
}

response2 = requests.post("https://dekucourage.app.n8n.cloud/webhook-test/b1e04ac0-1204-407d-ae4f-dcbbb5c0764a", data = data)
print(f"POST response = {response2.text}")
    
                                                                                                                        