import time
import requests
# End point
    url = "https://contract.mexc.com/api/v1/contract/kline/"
    symbol = "BTC_USDT"
    prices = []

def calculate_ema(prices, period=10):
    if len(prices) == 10:
        sma = sum(prices) / period
        ema = sma
    smoothing = 2 / (period + 1)
    for price in prices:
        ema = (price[-1] - ema) * smoothing + ema
        return ema

while True:
    # Get close price then stores in list
    if time.localtime().tm_sec == 0:
        r = requests.get(url+symbol)
        if r.status_code == 200:
            responses = r.json()
            if responses["success"]:
                data = responses["data"]
                prices.append(data["close"][-1])
                print(prices)
                time.sleep(1)

    if len(prices) == 10:
        caculate_ema(prices)
        print(f"ema value is: {caculate_ema(prices)}")
        time.sleep(1)