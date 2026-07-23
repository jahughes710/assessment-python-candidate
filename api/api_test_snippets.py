# Implement the following validations using python:
# 1. Validate that the response status code is 200. If not, throw an exception.
# 2. Validate that all required fields are present in the response. 
# 3. If all mandatory fields are present, validate that the email address is in a valid format (contains @ and .). If invalid, throw an exception.

response = {
    "status_code": 200,
    "data": {
        "userId": 123,
        "userName": "test",
        "email": "test#test.com"
    }
}
 
required_fields = [
    "userId",
    "userName",
    "email"
]