class CheckoutPage:
    def __init__(self, page):
        self.page = page

    def start(self):
        self.page.locator("[data-test='checkout']").click()

    def fill_details(self, first, last, postal):
        self.page.locator("#first-name").fill(first)
        self.page.locator("#last-name").fill(last)
        self.page.locator("#postal-code").fill(postal)
        self.page.locator("#continue").click()

    def finish(self):
        self.page.locator("#finish").click()
