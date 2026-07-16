import requests
from typing import Dict, Optional

BASE_URL = "https://fakerestapi.azurewebsites.net"


class ApiTest:
    def __init__(self, base_url: str = BASE_URL):
        pass
    

    def _make_request(self, method: str, endpoint: str, **kwargs) -> requests.Response:
        pass


    def get(self, endpoint: str, params: Optional[Dict] = None) -> Dict:
        pass


    def post(self, endpoint: str, data: Dict) -> Dict:
        pass


    def put(self, endpoint: str, data: Dict) -> Dict:
        pass


    def patch(self, endpoint: str, data: Dict) -> Dict:
        pass


    def delete(self, endpoint: str) -> Dict:
        pass