import requests
import sys

if len(sys.argv) == 2:
    try:
        bitcoin = float(sys.argv[1])
    except ValueError:
        sys.exit('Command-line argument is not a number')
else:
    sys.exit('Missing command-line argument')


try:
    response = requests.get('https://api.coindesk.com/v1/bpi/currentprice.json')
    result = response.json()
    price = result["bpi"]["USD"]["rate_float"]
    total_price = price * bitcoin
    print(f"${total_price:,.4f}")

except requests.RequestException:
    sys.exit('Request Exception')


