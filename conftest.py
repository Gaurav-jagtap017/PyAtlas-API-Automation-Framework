import uuid
import requests
import pytest

@pytest.fixture(scope="session")
def create_user():
    unique = uuid.uuid4().hex[:6]
    payload = {
        "email": f"gaurav017{unique}@autotest.com",
        "password": "Autotestg@017"
    }
    new_user_details = {"name": "abcd", "email": f"gaurav017{unique}@autotest.com", "password": "Autotestg@017", "title": "Mr",
                        "birth_date": 30, "birth_month": 3, "birth_year": 2000, "firstname": "abcd",
                        "lastname": "efg017", "company": "xyz", "address1": "lala", "address2": "ok",
                        "country": "india", "zipcode": 414050, "state": "Maharastra", "city": "Pune",
                        "mobile_number": 5431001234}
    user_details= {"user_email_password": payload,
                   "new_user_details": new_user_details}

    response = requests.post("https://automationexercise.com/api/createAccount", data=new_user_details)
    assert response.status_code == 200 or 201
    yield user_details
    new_response = requests.delete("https://automationexercise.com/api/deleteAccount", data= payload)
    assert response.status_code == 200 or 404
