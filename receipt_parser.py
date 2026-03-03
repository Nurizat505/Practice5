import re
import json


def read_file(filename):
    file = open(filename, "r", encoding="utf-8")
    text = file.read()
    file.close()
    return text


def get_prices(text):
    prices = re.findall(r"\d[\d\s]*,\d{2}", text)

    numbers = []
    for p in prices:
        clean = p.replace(" ", "")
        clean = clean.replace(",", ".")
        numbers.append(float(clean))

    return numbers


def get_products(text):
    products = re.findall(r"\d+\.\n(.+)", text)
    return products


def calculate_total(numbers):
    total = 0
    for n in numbers:
        total += n
    return total


def get_datetime(text):
    match = re.search(r"Время:\s*([\d\.]+\s[\d:]+)", text)
    if match:
        return match.group(1)
    return None


def get_payment_method(text):
    match = re.search(r"Банковская карта|Наличные", text)
    if match:
        return match.group()
    return None


def get_receipt_total(text):
    match = re.search(r"ИТОГО:\n([\d\s]+,\d{2})", text)
    if match:
        total = match.group(1)
        total = total.replace(" ", "")
        total = total.replace(",", ".")
        return float(total)
    return None



def main():
    text = read_file("raw.txt")

    prices = get_prices(text)
    products = get_products(text)
    calculated_total = calculate_total(prices)
    receipt_total = get_receipt_total(text)
    datetime = get_datetime(text)
    payment = get_payment_method(text)

    result = {
        "products": products,
        "prices": prices,
        "calculated_total": calculated_total,
        "receipt_total": receipt_total,
        "datetime": datetime,
        "payment_method": payment
    }

    print(json.dumps(result, indent=4, ensure_ascii=False))


if __name__ == "__main__":
    main()