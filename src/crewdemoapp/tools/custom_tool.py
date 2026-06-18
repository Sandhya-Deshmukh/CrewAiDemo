import yfinance as yf
from crewai.tools import tool
@tool("Get stock Data")
def get_stock_data(ticker:str)->str:
    """Get Cureent Price and Symbol for the Given Ticket."""
    stock=yf.Ticker(ticker)
    info=stock.info
    current_price=info.get('currentPrice','N/A')
    previous_close=info.get('previousClose','N/A')

    if current_price != 'N/A' and previous_close != 'N/A':
        pct_change=((current_price - previous_close)/previous_close)*100
        prcie_info=f'Price{current_price:.2f} ({pct_change:.2f})'
    else:
        prcie_info='No Price Data Avilable'

    news=stock.news
    headline=[]
    for news_item in news[:8]:
        title = news_item['content'].get('title','').strip()
    if title:
         headline.append(f'- {title}')
    if not headline:
           headline="No Headline"
           news_text='\n'.join(headline)

    return f'{prcie_info}\n{news_text}'

