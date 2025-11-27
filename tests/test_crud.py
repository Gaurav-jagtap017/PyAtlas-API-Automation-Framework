from utils.api_client import ClientAPI
from utils.logger import logger
from schema_data.schema_details import *
from jsonschema import validate

api_client1 = ClientAPI("https://automationexercise.com/api")     #created object of ClientAPI class and passed base_url

#API 1: Get All Products List
def test_get_products_list():
    logger.info("Starting get_products_list test")

    response = api_client1.get("/productsList", headers=None)
    logger.info(f"Response status: {response.status_code}")
    logger.info(f"Response body: {response.json()}")

    assert response.status_code == 200
    validate(response.json(), product_list_data)
    logger.info("get_products_list test completed successfully")

#API 2: POST To All Products List
def test_post_products_list():
    logger.info("Starting post_products_list test")

    response = api_client1.post("/productsList")
    logger.info(f"Response body: {response.json()}")

    assert response.json()["responseCode"] == 405
    assert response.json()["message"] == "This request method is not supported."
    logger.info("post_products_list test completed successfully")

#API 3: Get All Brands List
def test_get_brands_list():
    logger.info("Starting get_brands_list test")

    response = api_client1.get("/brandsList")
    logger.info(f"Response body: {response.json()}")

    assert response.status_code ==200
    validate(response.json(), brands_list_data)
    logger.info("get_brands_list test completed successfully")

#API 4: PUT To All Brands List
def test_put_brands_list():
    logger.info("Starting put_brands_list test")

    response = api_client1.put("/brandsList")
    logger.info(f"Response body: {response.json()}")

    assert response.json()["responseCode"] == 405
    assert response.json()["message"] == "This request method is not supported."
    logger.info("put_brands_list test completed successfully")


#API 5: POST To Search Product top
payload = {"search_product":"top"}
def test_post_search_product_top():
    logger.info("Starting post_search_product_top test")

    response = api_client1.post("/searchProduct", payload)
    logger.info(f"Response body: {response.json()}")

    assert response.status_code == 200
    validate(response.json(), search_product_top)
    logger.info("post_search_product_top test completed successfully")

#API 6: POST To Search Product without search_product parameter
def test_post_search_product_empty():
    logger.info("Starting post_search_product_empty test")

    response = api_client1.post("/searchProduct")
    logger.info(f"Response body: {response.json()}")

    assert response.json()["responseCode"] == 400
    assert response.json()["message"] == "Bad request, search_product parameter is missing in POST request."
    logger.info("post_search_product_empty test completed successfully")

#API 7: POST To Verify Login with valid details
#use your own valid credentials here, pass into valid_users.
def test_post_valid_login(create_user):
    logger.info("Starting post_valid_login test")

    valid_user= create_user["user_email_password"]
    response = api_client1.post("/verifyLogin", valid_user)   #this valid_users coming from config.py
    logger.info(f"Response body: {response.json()}")

    assert response.status_code == 200
    assert response.json()["message"] == 'User exists!'
    logger.info("post_valid_login test completed successfully")

#API 8: POST To Verify Login without email parameter
def test_post_without_email_login():
    logger.info("Starting post_without_email_login test")

    no_email_user = {"password": "Autotestg@017"}
    response = api_client1.post("/verifyLogin", no_email_user)
    logger.info(f"Response body: {response.json()}")

    assert response.json()["responseCode"] == 400
    assert response.json()["message"] == "Bad request, email or password parameter is missing in POST request."
    logger.info("post_without_email_login test completed successfully")

#API 9: DELETE To Verify Login
def test_delete_verify_login():
    logger.info("Starting delete_verify_login test")

    response = api_client1.delete("/verifyLogin")
    logger.info(f"Response body: {response.json()}")

    assert response.json()["responseCode"] == 405
    assert response.json()["message"] == "This request method is not supported."
    logger.info("delete_verify_login test completed successfully")

#API 10: POST To Verify Login with invalid details
def test_post_invalid_login():
    logger.info("Starting post_invalid_login test")

    invalid_user = {"email": "abcde@autot.com", "password": "Abcde@123"}
    response = api_client1.post("/verifyLogin", invalid_user)
    logger.info(f"Response body: {response.json()}")

    assert response.json()["responseCode"] == 404
    assert response.json()["message"] == "User not found!"
    logger.info("post_invalid_login test completed successfully")

#API 11: POST To Create/Register User Account
def test_post_register_user_account(create_user):
    logger.info("Starting post_register_user_account test")
    payload= create_user["user_email_password"]     # inside the conftest.py file we are already creating the users.
    logger.info(f"New users name and email: {payload}")
    logger.info("post_register_user_account test completed successfully")

#API 12: DELETE METHOD To Delete User Account
def test_delete_user_account(create_user):
    logger.info("Starting delete_user_account test")
    payload= create_user["user_email_password"]
    response = api_client1.delete(f"/deleteAccount", payload)
    logger.info(f"Response body: {response.json()}")

    assert response.json()["responseCode"] == 200
    assert response.json()["message"] == "Account deleted!"

    response2 = api_client1.get(f"/getUserDetailByEmail?email={payload['email']}")
    logger.info(f"GET Response body: {response2.json()}")

    assert response2.json()["responseCode"] == 404
    assert response2.json()["message"] == "Account not found with this email, try another email!"
    logger.info("delete_user_account test completed successfully")

#API 13: PUT METHOD To Update User Account
def test_put_update_user_account(create_user):
    logger.info("Starting put_update_user_account test")

    payload=create_user["new_user_details"]   # all_user_details
    payload["name"] = "new_name"  # changed username and updated is 'new_name'
    payload["birth_date"] = 10  # changed birth_date and updated is '10'

    response = api_client1.put("/updateAccount", payload)
    logger.info(f"Response body: {response.json()}")

    assert response.json()["responseCode"] == 200
    assert response.json()["message"] == "User updated!"
    logger.info("put_update_user_account test completed successfully")

#API 14: GET user account detail by email
def test_get_user_account_with_email(create_user):
    logger.info("Starting get_user_account_with_email test")

    payload = create_user['new_user_details']
    response = api_client1.get(f"/getUserDetailByEmail?email={payload['email']}")
    logger.info(f"Response body: {response.json()}")

    assert response.json()["responseCode"] == 200
    for key in payload:
        if key == "password" or "mobile_number":      #This api will not return password and mobile_number so no need to check.
            pass
        else:
            assert response.json()["user"][key] == payload[key]
    logger.info("get_user_account_with_email test completed successfully")




