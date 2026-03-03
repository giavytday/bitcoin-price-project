import pandas as pd
import plotly.graph_objects as go
from pycoingecko import CoinGeckoAPI
import datetime

# 1. Initialize the API client
cg = CoinGeckoAPI()

# 2. Fetch Bitcoin data for the last 30 days in USD
# This returns a dictionary containing prices, market caps, and volumes
bitcoin_data = cg.get_coin_market_chart_by_id(id='bitcoin', vs_currency='usd', days=30)

# 3. Extract the 'prices' list from the dictionary
bitcoin_price_data = bitcoin_data['prices']

# 4. Convert the list into a Pandas DataFrame
data = pd.DataFrame(bitcoin_price_data, columns=['TimeStamp', 'Price'])

# 5. Convert Unix Timestamps (milliseconds) to readable Dates
data['date'] = data['TimeStamp'].apply(lambda d: datetime.date.fromtimestamp(d/1000.0))

# 6. Group by date to find the Min, Max, Open (first), and Close (last) price for each day
candlestick_data = data.groupby(data.date, as_index=False).agg({
    "Price": ['min', 'max', 'first', 'last']
})

# 7. Create the Candlestick Chart using Plotly
fig = go.Figure(data=[go.Candlestick(
    x=candlestick_data['date'],
    open=candlestick_data['Price']['first'],
    high=candlestick_data['Price']['max'],
    low=candlestick_data['Price']['min'],
    close=candlestick_data['Price']['last']
)])

# 8. Clean up the layout and show the chart
fig.update_layout(
    title='Bitcoin Price Last 30 Days',
    yaxis_title='BTC Price (USD)',
    xaxis_rangeslider_visible=False
)

fig.show()