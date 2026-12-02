import pytest
from playwright.sync_api import expect
from pages.checkout_page import CheckoutPage
from utils.data_builders import build_customer

@pytest.mark.req("REQ-004")
def test_add_item_updates_cart_badge(logged_in):
    logged_in.add_to_cart("sauce-labs-backpack")
    logged_in.page.wait_for_timeout(2000)
    expect(logged_in.cart_badge).to_have_text("1")

@pytest.mark.req("REQ-005")
def test_checkout_happy_path(page, logged_in):
    logged_in.add_to_cart("sauce-labs-backpack")
    logged_in.cart_link.click()
    checkout = CheckoutPage(page)
    checkout.start()
    checkout.fill_details(**build_customer())
    checkout.finish()
    expect(page.locator(".complete-header")).to_have_text("Thank you for your order!")
