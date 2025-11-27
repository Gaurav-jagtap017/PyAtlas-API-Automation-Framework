import requests

class ClientAPI:
    def __init__(self, base_url):
        self.base_url = base_url

    def get(self, endpoint, payload=None, headers=None):
        return requests.get(self.base_url+endpoint, data=payload, headers=headers)

    def post(self, endpoint, payload=None, json=None, headers=None):
        return requests.post(self.base_url + endpoint, data=payload, json=json, headers=headers)

    def put(self, endpoint, data=None, json=None, headers=None):
        return requests.put(self.base_url+endpoint, data=data, json=json, headers=headers)

    def delete(self, endpoint, data=None, json=None, headers=None):
        return requests.delete(self.base_url+endpoint, data=data, json=json, headers=headers)