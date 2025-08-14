def extract_stock_data(ticker, start_date, end_date):
    """
    Extract stock data for a given ticker symbol between specified dates.
    Args:
        ticker (str): The stock ticker symbol.
        start_date (str): The start date for data extraction in 'YYYY-MM-DD'format.
        end_date (str): The end date for data extraction in 'YYYY-MM-DD'format.
    Returns:
        pd.DataFrame: A DataFrame containing the stock data with columns for date, open, high, low, close, volume, and ajusted close.
    """
    import yfinance as yf
    
    stock_data = yf.download(ticker, start=start_date, end=end_date)
    stock_data.reset_index(inplace=True)
    return stock_data
