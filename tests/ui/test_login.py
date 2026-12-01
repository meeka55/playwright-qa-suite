import pytest
from playwright.sync_api import expect
from pages.login_page import LoginPage

@pytest.mark.req("REQ-001")
def test_valid_login_shows_products(logged_in):
    expect(logged_in.title).to_have_text("Products")

@pytest.mark.req("REQ-002")
def test_locked_out_user_sees_error(page):
    login = LoginPage(page)
    login.open()
    login.login("locked_out_user", "secret_sauce")
    expect(login.error).to_contain_text("locked out")

@pytest.mark.req("REQ-003")
def test_wrong_password_is_rejected(page):
    login = LoginPage(page)
    login.open()
    login.login("standard_user", "wrong")
    expect(login.error).to_contain_text("do not match")
