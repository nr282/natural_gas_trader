"""
Trades Natural Gas State by State using Professional Weather Data and Novel Correlation Theory.


"""


import requests
import json
import pandas as pd
import time
import logging
from datetime import datetime, timedelta

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)


def get_gas_consumption_data(state,
                             start_date,
                             end_date,
                             current_date):

    url = "https://predictgas-671385643237.us-east4.run.app"
    content_type = "application/json"
    auth = ""
    payload = {
        "start_date": start_date,
        "end_date": end_date,
        "current_date": current_date,
        "state": state
    }
    headers = {"Content-Type": "application/json"}
    response = requests.get(url, headers=headers, params=payload)
    df = pd.DataFrame.from_dict(response.json())
    return df

def get_consumption(state,
                     start_date,
                     end_date,
                     current_date):
    """
    Residential Consumption Data will be provided between
        1. start date: first day in time series
        2. end date: last day in time series
    based around current date.

    Current date is the T Zero Date. The T Zero Date is the date
    upon which information is available.
    Dates before T0 can use historical data and dates after T0 must use forecast data

    """

    df = get_gas_consumption_data(state,
                             start_date,
                             end_date,
                             current_date)

    return df

def get_consumption(state,
                     start_date,
                     end_date,
                     current_date):
    """
    Residential Consumption Data will be provided between
        1. start date: first day in time series
        2. end date: last day in time series
    based around current date.

    Current date is the T Zero Date. The T Zero Date is the date
    upon which information is available.
    Dates before T0 can use historical data and dates after T0 must use forecast data

    """

    df = get_gas_consumption_data(state,
                             start_date,
                             end_date,
                             current_date)

    return df



def get_natural_gas_predictions():

    states = ["New Jersey",
              "New York",
              "Pennsylvania",
              "Texas",
              "California",
              "Virginia",
              "Maryland"]
    current_date_dt = datetime.now()
    current_date = current_date_dt.strftime("%Y-%m-%d")
    begin_date = current_date_dt - timedelta(days=30)
    end_date = current_date_dt + timedelta(days=30)
    dates = [datetime.now() - timedelta(days=t_minus) for t_minus in range(1,7)]
    dates = sorted(dates)
    dates = [datetime.strftime(date, "%Y-%m-%d") for date in dates]
    for curr in dates:
        total = 0
        for state in states:
            logging.info(f"Processing State {state} for date {curr}")
            df = get_consumption(state,
                                 "2012-01-01",
                                 "2027-01-31",
                                 curr)

            df['Date'] = pd.to_datetime(df['Date'])
            df = df[df["Date"] >= begin_date]
            df = df[df["Date"] <= end_date]
            tot = df["Value"].sum()
            logging.info(f"Total Natural Gas Consumption {tot} for the current date is {curr}")
            total += tot

        logging.info(f"Total Natural Gas Consumption with total {total} for the date is {curr}")



if __name__ == "__main__":
    get_natural_gas_predictions()


