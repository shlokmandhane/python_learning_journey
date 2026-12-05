#WAF to convert USD to INR:

def convert(usd_value):
    inr_value = usd_value * 94
    print(usd_value, "USD = ", inr_value, "INR")

convert(2)