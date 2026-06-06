import requests

# 1. Create (POST)
url = "http://127.0.0.1:5000/employees"
payload = {
    "name": "Ashish",
    "role": "Software Engineer"
}

response = requests.post(url, json=payload)

print(response.status_code)
print(response.json())


# 2. UPDATE (PUT)
put_url = "http://127.0.0.1:5000/employee/1"
updated_data = {"name": "Vikas", "role": "Lead Engineer"}

put_response = requests.put(put_url, json=updated_data)
print("PUT Status:", put_response.status_code)
print("PUT Response:", put_response.json())

# 3. DELETE
delete_url = "http://127.0.0.1:5000/employee/1"

delete_response = requests.delete(delete_url)
print("DELETE Status:", delete_response.status_code)
print("DELETE Response:", delete_response.json())
