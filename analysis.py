import pandas as pd

# Load data
df = pd.read_csv("stock.csv")

print("Stock Data:")
print(df)

# Average price
avg_price = df['Close'].mean()
print("\nAverage Price:", avg_price)
df['Date'] = pd.to_datetime(df['Date'])
import matplotlib.pyplot as plt

plt.plot(df['Date'], df['Close'])
plt.title("Stock Price Trend")
plt.xlabel("Date")
plt.ylabel("Price")
plt.show()
trend = df['Close'].diff()
print("\nDaily Change:")
print(trend)