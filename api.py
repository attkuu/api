#!/bin/python3

import sys
import requests

# Get token
try:
    token_response = requests.post("http://10.3.10.104:3000/api/token", timeout=5)
    token_data = token_response.json()
    auth_token = token_data.get("token")
    print("Token obtained.")
except requests.exceptions.RequestException:
    print("Could not connect")
    sys.exit(1)

# Verify token
try:
    headers_for_verify = {"Authorization": f"Bearer {auth_token}",}
    verify_response = requests.post("http://10.3.10.104:3000/api/verify", headers=headers_for_verify, timeout=5)
    verification_data = verify_response.json()
    secret_value = verification_data.get("secret")
    print("Token verified.")
except requests.exceptions.RequestException:
    print("Could not connect")
    sys.exit(1)

# Get flag
try:
    headers_for_flag = {"Authorization": f"Bearer {auth_token}"}
    flag_body = {"secret": secret_value}
    flag_response = requests.post("http://10.3.10.104:3000/api/flag", headers=headers_for_flag, json=flag_body, timeout=5)
    flag_data = flag_response.json()
    print(flag_data)
except requests.exceptions.RequestException:
    print("Could not connect")
    sys.exit(1)
