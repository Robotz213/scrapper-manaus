# ruff: noqa: D100, D103
from selenium.webdriver.chrome.webdriver import WebDriver as Chrome
from selenium.webdriver.common.by import By
from selenium.webdriver.support.expected_conditions import (
    presence_of_all_elements_located,
    presence_of_element_located,
)
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait

from .elements import PortalDespesasManaus as El


def main() -> None:

    driver = Chrome()
    driver.get(El.LINK_DESPESAS)
    driver.get(El.LINK_DESPESAS)

    wait = WebDriverWait(driver, 10)

    tab_despesas = wait.until(
        presence_of_all_elements_located((By.CSS_SELECTOR, El.TABS)),
    )[0]

    select_data = Select(
        WebDriverWait(tab_despesas, 10).until(
            presence_of_all_elements_located((By.TAG_NAME, "select")),
        )[0],
    )

    select_data.select_by_value("number:2024")

    btn_consultar = WebDriverWait(tab_despesas, 10).until(
        presence_of_element_located((
            By.XPATH,
            "//button[contains(., 'Consultar')]",
        )),
    )
    btn_consultar.click()

    print("ok")  # noqa: T201
