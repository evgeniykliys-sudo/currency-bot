import xml.etree.ElementTree as ET

import requests

CBR_URL = "https://www.cbr.ru/scripts/XML_daily.asp"


def _fetch_rates() -> dict[str, float]:
    response = requests.get(CBR_URL, timeout=10)
    response.encoding = "windows-1251"
    root = ET.fromstring(response.text)

    rates = {}
    for valute in root.findall("Valute"):
        code = valute.find("CharCode").text
        nominal = int(valute.find("Nominal").text)
        value = float(valute.find("Value").text.replace(",", "."))
        rates[code] = value / nominal

    return rates


def get_rate(code: str) -> float | None:
    rates = _fetch_rates()
    return rates.get(code)


def get_all_rates(codes: list[str]) -> dict[str, float]:
    rates = _fetch_rates()
    return {code: rates[code] for code in codes if code in rates}
