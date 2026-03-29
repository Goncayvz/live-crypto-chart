import requests
import csv
from datetime import datetime
import matplotlib.pyplot as plt
import matplotlib.animation as animation

CSV_FILE = "data.csv"


def get_crypto_prices():
    url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum&vs_currencies=usd"
    data = requests.get(url).json()
    return data["bitcoin"]["usd"], data["ethereum"]["usd"]


def save_to_csv(btc, eth):
    now = datetime.now()
    with open(CSV_FILE, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([now, btc, eth])


def read_csv():
    dates, btc_prices, eth_prices = [], [], []
    try:
        with open(CSV_FILE, "r") as file:
            reader = csv.reader(file)
            for row in reader:
                dates.append(datetime.strptime(row[0], "%Y-%m-%d %H:%M:%S.%f"))
                btc_prices.append(float(row[1]))
                eth_prices.append(float(row[2]))
    except FileNotFoundError:
        pass
    return dates, btc_prices, eth_prices


# 🎨 Canlı animasyon fonksiyonu
def animate(i):
    btc, eth = get_crypto_prices()
    save_to_csv(btc, eth)

    dates, btc_prices, eth_prices = read_csv()
    if len(dates) > 10:
        dates = dates[-10:]
        btc_prices = btc_prices[-10:]
        eth_prices = eth_prices[-10:]

    ax.clear()
    ax.plot(dates, btc_prices, color='orange', marker='o', label="BTC", linewidth=2)
    ax.plot(dates, eth_prices, color='purple', marker='s', label="ETH", linewidth=2)

    # Noktaların üzerinde fiyat yazısı
    for x, y in zip(dates, btc_prices):
        ax.text(x, y, f"{y:.0f}", color='orange', fontsize=8, ha='center', va='bottom')
    for x, y in zip(dates, eth_prices):
        ax.text(x, y, f"{y:.0f}", color='purple', fontsize=8, ha='center', va='bottom')

    ax.set_xlabel("Zaman")
    ax.set_ylabel("Fiyat (USD)")
    ax.set_title("Canlı Kripto Fiyat Grafiği")
    ax.legend()
    plt.gcf().autofmt_xdate()
    plt.grid(True, linestyle='--', alpha=0.5)


if __name__ == "__main__":
    fig, ax = plt.subplots(figsize=(10, 5))
    ani = animation.FuncAnimation(fig, animate, interval=5000)  # her 5 saniye güncelle
    plt.tight_layout()
    plt.show()
