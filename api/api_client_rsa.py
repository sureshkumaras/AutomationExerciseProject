# api_client_rsa.py
import requests

class APIClientRSA:
    def __init__(self, base_url):
        self.base_url = base_url

    def get(self, endpoint, params=None, headers=None):
        url = f"{self.base_url}{endpoint}"
        response = requests.get(
            url,
            params=params,
            headers=headers
        )
        return response

    def post(self, endpoint, data=None, json=None, headers=None):
        url = f"{self.base_url}{endpoint}"
        response = requests.post(
            url,
            data=data,
            json=json,
            headers=headers
        )
        return response

    def put(self, endpoint, data=None, json=None, headers=None):
        url = f"{self.base_url}{endpoint}"
        response = requests.put(
            url,
            data=data,
            json=json,
            headers=headers
        )
        return response

    def delete(self, endpoint, data=None, json=None, headers=None ):
        url = f"{self.base_url}{endpoint}"
        response = requests.delete(
            url,
            headers=headers,
            data=data,
            json=json
        )
        return response