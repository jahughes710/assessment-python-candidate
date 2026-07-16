try:
    from .api_test import ApiTest
except ImportError:
    from api_test import ApiTest

if __name__ == "__main__":
    api = ApiTest()
    print(api.base_url)
    print("-" * 100)
    print(api.get("/api/v1/Users"))
    print("-" * 100)
    print(api.get("/api/v1/Users/2"))
    print("-" * 100)
    new_user_request_body = {
        "id": 12,
        "userName": "UserName 12",
        "password": "Password 12"
        }
    print(api.post("api/v1/Users/", new_user_request_body))
    print("-" * 100)
