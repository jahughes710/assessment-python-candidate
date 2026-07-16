# API TEST

## Theory

1. What library would you use to write API e2e tests?
2. What are common status codes in HTTP, and what do they signify (e.g., 200, 201, 400, 401, 404, 500)?
3. What are HTTP methods and when would you use them?
4. What is the role of the requests library in Python, and how does it handle query parameters?
5. How can you handle API authentication in Python?
6. How would you design an API to be versioned without breaking existing clients?
7. How would you test an API endpoint in Python using unittest or pytest?

## Practical

You are tasked with automating REST API testing for the `/api/v1/Users` endpoints of the [Fake Rest API](https://fakerestapi.azurewebsites.net/index.html). Here are some helpful details:

* Host: `https://fakerestapi.azurewebsites.net`
* Endpoints in scope:
  * `GET /api/v1/Users` — Returns all users
  * `GET /api/v1/Users/{id}` — Returns user by ID
  * `POST /api/v1/Users` — Creates a new user

**Mission**: Implement a reusable, extensible, and decoupled structure for automating API tests for these endpoints.

Please ensure your implementation (as much as possible):

* Applies OOP principles:
* Encapsulate Model data using Python classes.
* Create modular and reusable API client(s)
* Use interfaces or abstractions where relevant.
* Favour decoupling:
  * Keep the HTTP/API logic separate from test logic.
  * Structure code such that models, service/proxy clients, and utilities are reusable for potential future endpoints.
  * Demonstrates full QA coverage for each case:
  * Provide assertions for what you think it should be validate.
  * Justify your test assertions (discussion).
  * Required elements (suggestions):
    * Models to representing the Entities (e.g. User).
    * An API wrapper/service class to abstract the REST calls.
    * Test class implementing at least the 3 cases above using the abstraction(s).
    * Optionally: utility classes for data generation, validation, common test setup, etc.

Further Discussion (no code to be implemented):

* How you would extend this structure if new endpoints or new model fields are introduced.
* Briefly describe your design choices.
* You may use any Python testing and assertion framework you are comfortable with, but keep your implementation idiomatic and focused on clean structure and best practices.
