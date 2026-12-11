import requests

def fetch_random_stock_freeapi():
    url = "https://prod-main-api-704464-00tre1p1erm.compute.instacloud-edge.com/api/v1/public/stocks/stock/random"
    data = requests.get(url).json()

    if data["success"] and "data" in data:
        stock_name = data["data"]["Name"]
        market_cap = data["data"]["MarketCap"]
        current_price = data["data"]["CurrentPrice"]
        return stock_name,market_cap,current_price
    else:
        raise Exception("Failed to fetch the data through api")

def main():
    try:
        stock_name,market_cap,current_price = fetch_random_stock_freeapi()
        print(f"Stock name is: {stock_name} \nMarket cap of stock is: {market_cap} \nCurrent price of stock is: {current_price}")
    except Exception as e:
        print(str(e))

if __name__ == "__main__":
    main()