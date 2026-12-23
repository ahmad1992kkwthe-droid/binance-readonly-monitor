
import os
import time
import hmac
import hashlib
import urllib.parse
import urllib.request
import json

BASE_URL = "https://api.binance.com"

COINS = [
    "BTCUSDT", "ETHUSDT", "SOLUSDT",
    "AVAXUSDT", "XRPUSDT", "ADAUSDT",
    "DOTUSDT", "LINKUSDT", "SEIUSDT"
]

def get_json(url, headers=None):
    req = urllib.request.Request(url, headers=headers or {})
    with urllib.request.urlopen(req, timeout=15) as response:
        return json.loads(response.read())

def market_prices():
    print("\n--- أسعار العملات ---")
    for symbol in COINS:
        try:
            url = BASE_URL + "/api/v3/ticker/price?symbol=" + symbol
            data = get_json(url)
            print(symbol, data["price"], "USDT")
                except Exception as e:
            print(symbol, "خطأ:", str(e))
def wallet_balance():
    api_key = os.getenv("BINANCE_API_KEY")
    secret = os.getenv("BINANCE_API_SECRET")

    if not api_key or not secret:
        print("\nبيانات المحفظة تحتاج إعداد أسرار التشغيل.")
        return

    params = {
        "timestamp": int(time.time() * 1000),
        "recvWindow": 5000
    }

    query = urllib.parse.urlencode(params)
    signature = hmac.new(
        secret.encode(),
        query.encode(),
        hashlib.sha256
    ).hexdigest()

    url = BASE_URL + "/api/v3/account?" + query + "&signature=" + signature

    try:
        data = get_json(url, {
            "X-MBX-APIKEY": api_key
        })

        print("\n--- أرصدة المحفظة ---")
        for item in data["balances"]:
            free = float(item["free"])
            locked = float(item["locked"])
            if free > 0 or locked > 0:
                print(item["asset"], "متاح:", free, "محجوز:", locked)

    except Exception:
        print("تعذر قراءة المحفظة. تحقق من إعدادات الاتصال والصلاحيات.")

if __name__ == "__main__":
    print("Binance Read Only Monitor")
    market_prices()
    wallet_balance()
