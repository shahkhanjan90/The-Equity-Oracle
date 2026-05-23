import pandas as pd
import yfinance as yf
from fastmcp import FastMCP

# Initialize FastMCP - the easiest way to build servers
mcp = FastMCP("EquityOracle")

@mcp.tool()
def get_portfolio_summary() -> str:
    """Reads the local portfolio CSV and returns the holdings."""
    df = pd.read_csv("portfolio.csv")
    return df.to_string()

@mcp.tool()
def get_live_price(ticker: str) -> str:
    """Fetches the latest market price for a given ticker (e.g., RELIANCE.NS)."""
    stock = yf.Ticker(ticker)
    price = stock.fast_info['last_price']
    currency = stock.info.get('currency', 'INR')
    return f"The current price of {ticker} is {price:.2f} {currency}"

if __name__ == "__main__":
    mcp.run()