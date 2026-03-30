"""Page object for the XE Currency Converter website."""

from __future__ import annotations

from playwright.sync_api import Page, TimeoutError as PlaywrightTimeoutError, expect
import re


class CurrencyConverterPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.amount_textbox = page.get_by_label("Amount")
        self.from_curr_dropdown = page.locator(
            "#midmarketFromCurrency").get_by_placeholder("Type to search...")
        self.to_curr_dropdown = page.locator(
            "#midmarketToCurrency").get_by_placeholder("Type to search...")
        self.convert_button = page.get_by_role(
            "button", name="Convert", exact=True)

    def navigate_to_xe_currency_converter_website(self, website_url: str) -> None:
        self.page.goto(website_url, wait_until="domcontentloaded")

    def verify_page_title(self, expected_title: str = "Xe: Currency Exchange Rates and International Money Transfers") -> None:
        expect(self.page).to_have_title(expected_title)

    def enter_amount(self, amount: str) -> None:
        self.amount_textbox.fill(str(amount))

    def select_from_currency(self, from_currency: str) -> None:
        self.from_curr_dropdown.click()
        self.page.get_by_role(
            "option", name=from_currency).locator("span").click()

    def select_to_currency(self, to_currency: str) -> None:
        self.to_curr_dropdown.click()
        self.page.get_by_role(
            "option", name=to_currency).locator("span").click()

    def click_on_convert_button(self) -> None:
        self.convert_button.click()

    def accept_first_alert(self) -> None:
        try:
            accept_button = self.page.locator("button", has_text="Accept")
            if accept_button.is_visible(timeout=10_000):
                accept_button.click()
        except PlaywrightTimeoutError:
            pass

    def extract_rate_values(self) -> list[str]:
        return self.page.eval_on_selector_all(
            'div[class*="unit-rates___StyledDiv"] p',
            "elements => elements.map(element => element.textContent)",
        )

    def get_first_big_rate_value(self) -> str:
        values = self.page.eval_on_selector_all(
            'p[class*="result__BigRate"]',
            "elements => elements.map(element => element.textContent.trim())",
        )
        if not values:
            raise ValueError("No conversion result found on the page")
        return values[0]

    def accept_cookies_if_present(self):
        # self.page.pause()
        self.page.wait_for_timeout(5000)
        cookie_button = self.page.get_by_role("button", name="Accept")
        if cookie_button.count() > 0:
            try:
                cookie_button.wait_for(state="visible", timeout=3000)
                cookie_button.click()
            except:
                pass

    def _select_currency(
        self,
        currency: str,
        dropdown,
        search_box_index: int,
        listbox_selector: str,
    ) -> None:
        currency_code = currency.strip().lower()

        dropdown.click()

        search_box = self.page.get_by_placeholder(
            "Type to search...").nth(search_box_index)
        expect(search_box).to_be_visible(timeout=10000)

        search_box.click()
        search_box.fill("")
        search_box.press_sequentially(currency_code, delay=150)

        option = self.page.locator(listbox_selector)
        option_item = option.locator(f"img[alt='{currency_code}']").first

        option_item.wait_for(state="visible", timeout=10000)
        option_item.scroll_into_view_if_needed()
        option_item.click()

    def to_currency(self, to_currency: str) -> None:
        self._select_currency(
            currency=to_currency,
            dropdown=self.to_curr_dropdown,
            search_box_index=1,
            listbox_selector="#midmarketToCurrency-listbox",
        )

    def from_currency(self, from_currency: str) -> None:
        self._select_currency(
            currency=from_currency,
            dropdown=self.from_curr_dropdown,
            search_box_index=0,
            listbox_selector="#midmarketFromCurrency-listbox",
        )

    def get_exchange_rate(self, from_currency: str, to_currency: str) -> str:
            # self.page.pause()
        locator = self.page.locator("span").filter(
            has_text=f"{from_currency}").filter(has_text=f"{to_currency}").first
        text = locator.inner_text()
        match = re.search(r"=\s*([\d.]+)", text)
        return match.group(1)
