# test_users.py
import pytest
import logging
import json
import allure
from api.api_client_ae import APIClientAE

logger = logging.getLogger(__name__)

# @pytest.fixture
# def api():
#     return APIClientAE()

#============================================================1 /api/productsList
def test_1_get_all_products_list(api):
    response = api.get(endpoint="/api/productsList")
    assert response.status_code == 200

    data = response.json()
    assert data["responseCode"] == 200
    logger.info("Products response: %s", data)

    allure.attach(
        json.dumps(data, indent=2),
        name="Products List Response",
        attachment_type=allure.attachment_type.JSON,
    )
#============================================================2
def test_2_post_to_all_products_list(api):
    response = api.post(endpoint="/api/productsList")
    assert response.status_code == 200

    data = response.json()
    assert data["responseCode"] == 405
    assert data["message"] == "This request method is not supported."

    allure.attach(
        json.dumps(data, indent=2),
        name="response data",
        attachment_type=allure.attachment_type.JSON,
    )
#============================================================3
def test_3_get_all_brands_list(api):
    response = api.get(endpoint="/api/brandsList")
    assert response.status_code == 200

    data = response.json()
    assert data["responseCode"] == 200

    allure.attach(
        json.dumps(data, indent=2),
        name="response data",
        attachment_type=allure.attachment_type.JSON,
    )
#============================================================4
def test_4_put_to_all_brands_list(api):
    response = api.put(endpoint="/api/brandsList")
    assert response.status_code == 200

    data = response.json()
    assert data["responseCode"] == 405
    assert data["message"] == "This request method is not supported."

    allure.attach(
        json.dumps(data, indent=2),
        name="response data",
        attachment_type=allure.attachment_type.JSON,
    )
#============================================================5
def test_5_post_to_search_product(api):
    response = api.post(endpoint="/api/searchProduct", data={"search_product" : "Blue Top"})
    assert response.status_code == 200

    data = response.json()
    logger.info(type(data))
    logger.info(data)

    allure.attach(
        json.dumps(data, indent=2),
        name="response data",
        attachment_type=allure.attachment_type.JSON,
    )

    assert data["responseCode"] == 200
#============================================================6
def test_6_post_to_search_product_without_search_product_parameter(api):
    response = api.post(endpoint="/api/searchProduct")
    assert response.status_code == 200

    data = response.json()

    allure.attach(
        json.dumps(data, indent=2),
        name="response data",
        attachment_type=allure.attachment_type.JSON,
    )

    assert data["responseCode"] == 400
    assert data["message"] == "Bad request, search_product parameter is missing in POST request."
#============================================================7
def test_7_post_to_verify_login_with_valid_details(api):
    response = api.post(endpoint="/api/verifyLogin", data={"email" : "apiuser@gmai", "password" : "api123"})
    assert response.status_code == 200
    data = response.json()

    allure.attach(
        json.dumps(data, indent=2),
        name="response data",
        attachment_type=allure.attachment_type.JSON,
    )

    assert data["responseCode"] == 200
    assert data["message"] == "User exists!"
#============================================================8
def test_8_post_to_verify_login_without_email_parameter(api):
    response = api.post(endpoint="/api/verifyLogin", data={"password" : "api123"})
    assert response.status_code == 200
    data = response.json()

    allure.attach(
        json.dumps(data, indent=2),
        name="response data",
        attachment_type=allure.attachment_type.JSON,
    )

    assert data["responseCode"] == 400
    assert data["message"] == "Bad request, email or password parameter is missing in POST request."
#============================================================9
def test_9_delete_to_verify_login(api):
    response = api.delete(endpoint="/api/verifyLogin")
    assert response.status_code == 200
    data = response.json()

    allure.attach(
        json.dumps(data, indent=2),
        name="response data",
        attachment_type=allure.attachment_type.JSON,
    )

    assert data["responseCode"] == 405
    assert data["message"] == "This request method is not supported."
#============================================================10
def test_10_post_to_verify_login_with_invalid_details(api):
    response = api.post(endpoint="/api/verifyLogin", data={"email" : "dummyuser@gmai", "password" : "dummyp123"})
    assert response.status_code == 200
    data = response.json()

    allure.attach(
        json.dumps(data, indent=2),
        name="response data",
        attachment_type=allure.attachment_type.JSON,
    )

    assert data["responseCode"] == 404
    assert data["message"] == "User not found!"
#==========================================================================================================11
@pytest.mark.xdist_group("register_new_API_user")
@pytest.mark.order(1)
@pytest.mark.dependency(name="API_register", scope="session")
def test_11_post_to_create_or_register_user_account(api):
    response = api.post(endpoint="/api/createAccount",
                        data={
                            "name": "owire",
                            "email": "wire@gmail.com",
                            "password": "123456",
                            "title": "Mr",
                            "birth_day": "22",
                            "birth_month": "10",
                            "birth_year": "1999",
                            "firstname": "wire",
                            "lastname": "wires",
                            "company": "intel",
                            "address1": "intel office",
                            "address2": "srr2",
                            "country": "India",
                            "zipcode": "50072",
                            "state": "karnataka",
                            "city": "BLR",
                            "mobile_number" : "1234567899"
                        })

    logger.info(response.status_code)
    data = response.json()

    allure.attach(
        json.dumps(data, indent=2),
        name="response data",
        attachment_type=allure.attachment_type.JSON,
    )

    assert data["responseCode"] == 201
    assert data["message"] == "User created!"
#============================================================12
@pytest.mark.xdist_group("register_new_API_user")
@pytest.mark.order(4)
@pytest.mark.dependency(depends=["API_get"], name="API_delete", scope="session")
def test_12_delete_method_to_delete_user_account(api):
    response = api.delete(endpoint="/api/deleteAccount", data={"email" : "wire@gmail.com", "password" : "123456"})
    assert response.status_code == 200
    data = response.json()

    allure.attach(
        json.dumps(data, indent=2),
        name="response data",
        attachment_type=allure.attachment_type.JSON,
    )

    assert data["responseCode"] == 200
    assert data["message"] == "Account deleted!"
#============================================================13
@pytest.mark.xdist_group("register_new_API_user")
@pytest.mark.order(2)
@pytest.mark.dependency(depends=["API_register"], name="API_update", scope="session")
def test_13_put_method_to_update_user_account(api):
    response = api.put(endpoint="/api/updateAccount",
                        data={
                            "name": "owire",
                            "email": "wire@gmail.com",
                            "password": "123456",
                            "title": "Mr",
                            "birth_day": "22",
                            "birth_month": "10",
                            "birth_year": "2000",
                            "firstname": "wire",
                            "lastname": "wires",
                            "company": "intel",
                            "address1": "intel office",
                            "address2": "srr2",
                            "country": "India",
                            "zipcode": "50072",
                            "state": "karnataka",
                            "city": "Chennai",
                            "mobile_number" : "1234567899"
                        })

    logger.info(response.status_code)
    data = response.json()

    allure.attach(
        json.dumps(data, indent=2),
        name="response data",
        attachment_type=allure.attachment_type.JSON,
    )

    assert data["responseCode"] == 200
    assert data["message"] == "User updated!"
#============================================================14
@pytest.mark.xdist_group("register_new_API_user")
@pytest.mark.order(3)
@pytest.mark.dependency(depends=["API_update"], name="API_get", scope="session")
def test_14_get_user_account_detail_by_email(api):
    response = api.get(endpoint="/api/getUserDetailByEmail", params={"email" : "wire@gmail.com"})
    assert response.status_code == 200

    data = response.json()

    allure.attach(
        json.dumps(data, indent=2),
        name="Products List Response",
        attachment_type=allure.attachment_type.JSON,
    )

    assert data["responseCode"] == 200