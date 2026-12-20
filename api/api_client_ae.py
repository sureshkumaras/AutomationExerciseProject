# api_client.py
import requests

# from conftest import BASE_URL_AUTOMATION_EXERCISE


class APIClientAE:
    def __init__(self):
        self.base_url = "https://www.automationexercise.com/"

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

    def delete(self, endpoint, data=None, headers=None ):
        url = f"{self.base_url}{endpoint}"
        response = requests.delete(
            url,
            headers=headers,
            data=data
        )
        return response