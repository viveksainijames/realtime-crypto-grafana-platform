import random
import time
import mysql.connector

# Connect to your local MySQL Workbench instance
db = mysql.connector.connect(
    host="localhost",
    user="root",  # Your MySQL username
    password="YOUR_MYSQL_PASSWORD",  # Replace with your MySQL Workbench password
    database="market_data",
)

cursor = db.cursor()
btc_price = 65000.00

print("🚀 Data Feeder Started! Pushing live trades to MySQL every 1 second...")

try:
    while True:
        # Simulate realistic price fluctuation
        btc_price += random.uniform(-15.0, 15.0)
        volume = random.randint(1, 50)
        buy_sell = random.choice(["BUY", "SELL"])

        sql = "INSERT INTO crypto_ticks (asset, price, volume, buy_sell) VALUES (%s, %s, %s, %s)"
        val = ("BTC-USD", round(btc_price, 2), volume, buy_sell)

        cursor.execute(sql, val)
        db.commit()

        print(
            f"[{time.strftime('%H:%M:%S')}] Pushed: BTC @ ${round(btc_price, 2)} | Vol: {volume} | {buy_sell}"
        )
        time.sleep(1)  # Sleep for 1 second

except KeyboardInterrupt:
    print("\nStopped Data Feeder.")
    cursor.close()
    db.close()