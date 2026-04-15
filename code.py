import re

def normalize_phone(number, default_country_code="+1"):
    digits = re.sub(r"\D", "", number)
    if digits.startswith("00"):
        digits = "+" + digits[2:]
    elif digits.startswith("0"):
        digits = default_country_code + digits[1:]
    elif not digits.startswith("+"):
        digits = default_country_code + digits
    if not digits.startswith("+"):
        digits = "+" + digits
    return digits

def normalize_list(numbers, default_country_code="+1"):
    return [normalize_phone(n, default_country_code) for n in numbers]

if __name__ == "__main__":
    sample_numbers = [
        "0345-1234567",
        "+44 20 7946 0958",
        "001-541-754-3010",
        "(541) 754-3010",
        "07555 123456"
    ]
    normalized = normalize_list(sample_numbers, "+92")
    for n in normalized:
        print(n)
