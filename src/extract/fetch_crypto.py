import requests

def fetch_crypto_data():
    url = "https://api.coingecko.com/api/v3/simple/price"
    params = {
        "ids": "bitcoin,ethereum",
        "vs_currencies": "usd",
       # "include_24hr_vol": "true",
       # "include_24hr_change": "true",
      #  "include_last_updated_at": "true"
    }

    response = requests.get(url, params=params)

    if response.status_code != 200:
        raise Exception(f"API request failed: {response.status_code}")

    data = response.json()
    return data


if __name__ == "__main__":
    data = fetch_crypto_data()
    print(data)