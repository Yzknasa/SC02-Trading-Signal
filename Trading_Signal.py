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
        ema = (price[-1] - ema) * smoothing + em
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
#
#
#
#
# import time, requests
#
# url = "https://contract.mexc.com/api/v1/contract/kline/"
# symbol = "BTC_USDT"
# prices = []
# ema = float(input("Please enter the lastest ema value: "))
# # status =  # 0 = bearish 1 = bullish
#
# def calculate_lastest_ema():
#     lastest_ema = (prices[-1] - ema)*(2/200+1)+ ema
#     return lastest_ema
#
# def define_trend():
#     if prices[-1] > calculate_lastest_ema():
#         status = "bullish"
#         return status
#     elif prices[-1] < calculate_lastest_ema():
#         status = "bearish"
#         return status
#     else:
#         status = "unknown"
#         return status
#
# def store_price():
#     if define_trend() == "bullish":
#         high_price = (data["high"][-1])
#         return high_price
#     if define_trend() == "bearish":
#         low_price = (data["low"][-1])
#         return low_price
#     if define_trend() == "unknown":
#         return print("error")
#
#
#
#
#
#
# def calculate_stoploss():
#
#
# while True:
#     # Get close price then stores in list
#     if time.localtime().tm_sec == 0:
#         r = requests.get(url+symbol)
#         if r.status_code == 200:
#             responses = r.json()
#             if responses["success"]:
#                 data = responses["data"]
#                 prices.append(data["close"][-1])
#                 time.sleep(0.1)
#
