"""Stock analysis tools using yfinance - no API key required."""

from crewai.tools import tool
import yfinance as yf


@tool("Get Stock Price")
def get_stock_price(ticker: str) -> str:
    """Get current stock price and key market data for a given ticker symbol.
    Returns current price, market cap, volume, P/E ratio, dividend yield,
    and 52-week high/low range."""
    try:
        stock = yf.Ticker(ticker)
        info = stock.info

        current_price = info.get('currentPrice', info.get('regularMarketPrice', 'N/A'))
        previous_close = info.get('previousClose', 'N/A')
        open_price = info.get('open', info.get('regularMarketOpen', 'N/A'))
        market_cap = info.get('marketCap', 'N/A')
        volume = info.get('volume', info.get('regularMarketVolume', 'N/A'))
        pe_ratio = info.get('trailingPE', 'N/A')
        dividend_yield = info.get('trailingAnnualDividendYield', info.get('dividendYield', 'N/A'))
        fifty_two_week_high = info.get('fiftyTwoWeekHigh', 'N/A')
        fifty_two_week_low = info.get('fiftyTwoWeekLow', 'N/A')
        company_name = info.get('longName', ticker.upper())

        # Format dividend yield as percentage
        if dividend_yield not in ('N/A', None):
            # trailingAnnualDividendYield is in decimal form (0.0037 = 0.37%)
            if dividend_yield < 0.5:
                dividend_yield_str = f"{dividend_yield * 100:.2f}%"
            else:
                # dividendYield may already be in percentage form in newer yfinance
                dividend_yield_str = f"{dividend_yield:.2f}%"
        else:
            dividend_yield_str = 'N/A'

        # Format market cap for readability
        if market_cap not in ('N/A', None):
            if market_cap >= 1e12:
                market_cap_str = f"${market_cap / 1e12:.2f}T"
            elif market_cap >= 1e9:
                market_cap_str = f"${market_cap / 1e9:.2f}B"
            elif market_cap >= 1e6:
                market_cap_str = f"${market_cap / 1e6:.2f}M"
            else:
                market_cap_str = f"${market_cap:,.0f}"
        else:
            market_cap_str = 'N/A'

        # Format volume
        volume_str = f"{volume:,}" if isinstance(volume, (int, float)) else str(volume)

        return (
            f"Stock Price Data for {company_name} ({ticker.upper()}):\n"
            f"  Current Price: ${current_price}\n"
            f"  Previous Close: ${previous_close}\n"
            f"  Open: ${open_price}\n"
            f"  Market Cap: {market_cap_str}\n"
            f"  Volume: {volume_str}\n"
            f"  P/E Ratio (Trailing): {pe_ratio}\n"
            f"  Dividend Yield: {dividend_yield_str}\n"
            f"  52-Week High: ${fifty_two_week_high}\n"
            f"  52-Week Low: ${fifty_two_week_low}"
        )
    except Exception as e:
        return f"Error fetching stock price for {ticker}: {str(e)}"


@tool("Get Stock Fundamentals")
def get_stock_fundamentals(ticker: str) -> str:
    """Get fundamental financial data for a given ticker symbol.
    Returns revenue, profit margins, ROE, ROA, debt ratios,
    P/E ratios, growth metrics, and analyst price targets."""
    try:
        stock = yf.Ticker(ticker)
        info = stock.info

        total_revenue = info.get('totalRevenue', 'N/A')
        gross_margins = info.get('grossMargins', 'N/A')
        operating_margins = info.get('operatingMargins', 'N/A')
        profit_margins = info.get('profitMargins', 'N/A')
        roe = info.get('returnOnEquity', 'N/A')
        roa = info.get('returnOnAssets', 'N/A')
        debt_to_equity = info.get('debtToEquity', 'N/A')
        current_ratio = info.get('currentRatio', 'N/A')
        trailing_pe = info.get('trailingPE', 'N/A')
        forward_pe = info.get('forwardPE', 'N/A')
        peg_ratio = info.get('pegRatio', 'N/A')
        price_to_book = info.get('priceToBook', 'N/A')
        revenue_growth = info.get('revenueGrowth', 'N/A')
        earnings_growth = info.get('earningsGrowth', 'N/A')
        target_mean = info.get('targetMeanPrice', 'N/A')
        target_high = info.get('targetHighPrice', 'N/A')
        target_low = info.get('targetLowPrice', 'N/A')
        recommendation = info.get('recommendationKey', 'N/A')
        num_analysts = info.get('numberOfAnalystOpinions', 'N/A')
        company_name = info.get('longName', ticker.upper())

        def fmt_pct(val):
            """Format a decimal value as percentage."""
            if val not in ('N/A', None):
                return f"{val * 100:.2f}%"
            return 'N/A'

        # Format revenue
        if total_revenue not in ('N/A', None):
            if total_revenue >= 1e9:
                rev_str = f"${total_revenue / 1e9:.2f}B"
            elif total_revenue >= 1e6:
                rev_str = f"${total_revenue / 1e6:.2f}M"
            else:
                rev_str = f"${total_revenue:,.0f}"
        else:
            rev_str = 'N/A'

        return (
            f"Fundamental Data for {company_name} ({ticker.upper()}):\n"
            f"  Total Revenue: {rev_str}\n"
            f"  Gross Margins: {fmt_pct(gross_margins)}\n"
            f"  Operating Margins: {fmt_pct(operating_margins)}\n"
            f"  Profit Margins: {fmt_pct(profit_margins)}\n"
            f"  Return on Equity (ROE): {fmt_pct(roe)}\n"
            f"  Return on Assets (ROA): {fmt_pct(roa)}\n"
            f"  Debt to Equity: {debt_to_equity}\n"
            f"  Current Ratio: {current_ratio}\n"
            f"  Trailing P/E: {trailing_pe}\n"
            f"  Forward P/E: {forward_pe}\n"
            f"  PEG Ratio: {peg_ratio}\n"
            f"  Price to Book: {price_to_book}\n"
            f"  Revenue Growth: {fmt_pct(revenue_growth)}\n"
            f"  Earnings Growth: {fmt_pct(earnings_growth)}\n"
            f"  Analyst Target (Mean): ${target_mean}\n"
            f"  Analyst Target (High): ${target_high}\n"
            f"  Analyst Target (Low): ${target_low}\n"
            f"  Analyst Recommendation: {recommendation}\n"
            f"  Number of Analysts: {num_analysts}"
        )
    except Exception as e:
        return f"Error fetching fundamentals for {ticker}: {str(e)}"


@tool("Get Stock History")
def get_stock_history(ticker: str) -> str:
    """Get historical stock data for the past year for a given ticker symbol.
    Returns price statistics, volatility, average volume, and price changes
    over different time periods."""
    try:
        stock = yf.Ticker(ticker)
        hist = stock.history(period="1y")

        if hist.empty:
            return f"No historical data available for {ticker}"

        current = hist['Close'].iloc[-1]
        year_ago = hist['Close'].iloc[0]
        high = hist['High'].max()
        low = hist['Low'].min()
        avg_close = hist['Close'].mean()
        avg_volume = hist['Volume'].mean()

        # Calculate returns and volatility
        daily_returns = hist['Close'].pct_change().dropna()
        volatility = daily_returns.std() * (252 ** 0.5)  # Annualized
        year_change = ((current - year_ago) / year_ago) * 100

        # Recent performance
        if len(hist) >= 5:
            week_ago = hist['Close'].iloc[-5]
            week_change = f"{((current - week_ago) / week_ago) * 100:.2f}%"
        else:
            week_change = 'N/A'

        if len(hist) >= 21:
            month_ago = hist['Close'].iloc[-21]
            month_change = f"{((current - month_ago) / month_ago) * 100:.2f}%"
        else:
            month_change = 'N/A'

        if len(hist) >= 63:
            three_month_ago = hist['Close'].iloc[-63]
            three_month_change = f"{((current - three_month_ago) / three_month_ago) * 100:.2f}%"
        else:
            three_month_change = 'N/A'

        return (
            f"Historical Data for {ticker.upper()} (1 Year):\n"
            f"  Current Price: ${current:.2f}\n"
            f"  1-Year Ago Price: ${year_ago:.2f}\n"
            f"  1-Year Change: {year_change:.2f}%\n"
            f"  3-Month Change: {three_month_change}\n"
            f"  1-Month Change: {month_change}\n"
            f"  1-Week Change: {week_change}\n"
            f"  52-Week High: ${high:.2f}\n"
            f"  52-Week Low: ${low:.2f}\n"
            f"  Average Close (1Y): ${avg_close:.2f}\n"
            f"  Average Daily Volume: {avg_volume:,.0f}\n"
            f"  Annualized Volatility: {volatility * 100:.2f}%"
        )
    except Exception as e:
        return f"Error fetching history for {ticker}: {str(e)}"


@tool("Get Company News")
def get_company_news(ticker: str) -> str:
    """Get the latest news articles for a given ticker symbol.
    Returns the 5 most recent news headlines with publisher and links."""
    try:
        stock = yf.Ticker(ticker)
        news = stock.news

        if not news:
            return f"No recent news found for {ticker}"

        articles = []
        for i, item in enumerate(news[:5], 1):
            # Handle both old format (direct keys) and new format (nested under 'content')
            if 'content' in item:
                content = item['content']
                title = content.get('title', 'No title')
                publisher = content.get('provider', {}).get('displayName', 'Unknown')
                link = content.get('canonicalUrl', {}).get('url', 'No link')
            else:
                title = item.get('title', 'No title')
                publisher = item.get('publisher', 'Unknown')
                link = item.get('link', 'No link')

            articles.append(
                f"  {i}. {title}\n"
                f"     Source: {publisher}\n"
                f"     Link: {link}"
            )

        return f"Latest News for {ticker.upper()}:\n" + "\n".join(articles)
    except Exception as e:
        return f"Error fetching news for {ticker}: {str(e)}"
