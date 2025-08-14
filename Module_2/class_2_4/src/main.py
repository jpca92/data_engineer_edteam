from prefect import flow, task
from extract.extract import extract_stock_data

@flow
def etl_flow(ticker:str, start_date:str, end_date:str, mysql_table:str):
    raw_data = extract_stock_data(ticker, start_date, end_date)
    print(raw_data)
    # transformed_data = transform_data(raw_data)
    # load_to_mysql(transformed_data, mysql_table)

if __name__ == "__main__":
    etl_flow('AAPL', '2025-02-03', '2025-02-10', 'stock_prices')