"""Dynamic XE currency conversion tests generated from CSV data."""

from __future__ import annotations

import csv
import os
from pathlib import Path

import pytest
from dotenv import load_dotenv
from playwright.sync_api import Browser, Dialog, Page

from pages.currency_converter_page import CurrencyConverterPage
from utils.number_formatter import extract_and_format_number, multiply_first_rate_with_value


ROOT = Path(__file__).resolve().parents[1]
load_dotenv(ROOT / "env" / ".env.local")
CSV_PATH = ROOT / "test_data" / "curr_pair.csv"


with CSV_PATH.open(newline="", encoding="utf-8") as csv_file:
    RECORDS = list(csv.DictReader(csv_file))


@pytest.fixture()
def page(browser: Browser) -> Page:
    page = browser.new_page()

    def dismiss_dialog(dialog: Dialog) -> None:
        dialog.dismiss()

    page.on("dialog", dismiss_dialog)
    yield page
    page.close()


@pytest.mark.parametrize(
    "record",
    RECORDS,
    ids=[f"{row['FromCurrency']} to {row['ToCurrency']}" for row in RECORDS],
)
@pytest.mark.smoketest
def test_validate_currency_conversion(page: Page, record: dict[str, str]) -> None:
    base_url = os.getenv("URL2")
    if not base_url:
        raise EnvironmentError(
            "URL2 is not set. Create env/.env.local from the example file.")

    curr_conv_page = CurrencyConverterPage(page)

    curr_conv_page.navigate_to_xe_currency_converter_website(base_url)
    curr_conv_page.verify_page_title()
    curr_conv_page.accept_cookies_if_present()

    curr_conv_page.enter_amount(record["Amount"])
    curr_conv_page.from_currency(record["FromCurrency"])
    curr_conv_page.to_currency(record["ToCurrency"])

    curr_conv_page.click_on_convert_button()
    curr_conv_page.accept_first_alert()

    page.wait_for_timeout(50_00)
    rate_values = curr_conv_page.get_exchange_rate(
        record["FromCurrency"], record["ToCurrency"])
    print("rate_values  : ", rate_values)
    expected_result = multiply_first_rate_with_value(
        rate_values, float(record["Amount"]))

    first_big_rate_value = curr_conv_page.get_first_big_rate_value()
    actual_result = extract_and_format_number(first_big_rate_value)

    assert actual_result is not None, "Could not extract a numeric conversion result from the UI"
    assert expected_result == actual_result
