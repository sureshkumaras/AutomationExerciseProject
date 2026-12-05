# test_rsa_book.py
import pytest

from api.api_client_rsa import APIClientRSA


def test_1_add_book(api):
    response = api.post("/Library/Addbook.php", json={
        "name": "one in million 1",
        "isbn": "123",
        "aisle": "456",
        "author": "million"
    })
    assert response.status_code == 200
    print(response.json())

def test_2_get_book_by_id(api):
    response = api.get("/Library/GetBook.php", params={
        "ID" : 123456
    })
    assert response.status_code == 200
    print(response.json())

def test_3_get_book_by_author(api):
    response = api.get("/Library/GetBook.php", params={
        "AuthorName" : "million"
    })
    assert response.status_code == 200
    print(response.json())
    print(response.url)

def test_4_delete_book_by_id(api):
    response = api.delete("/Library/DeleteBook.php", json={
        "ID" : "123456"
    })
    assert response.status_code == 200
    print(response.json())