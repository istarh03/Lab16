"""
Program Name: Lab16_istarh03-1.py
Author: Istar Hagi
Purpose: Read Ohio's monthly unemployment rate (OHUR.csv, from FRED) and
         plot it as a time-series line graph using matplotlib. The plot
         is saved to ohio_unemployment.png.
Starter Code: None used. Data from FRED Economic Data
              (https://fred.stlouisfed.org/).
Date: December 6, 2026
"""

import csv
from datetime import datetime

import matplotlib.pyplot as plt

FILENAME = "OHUR.csv"
OUTPUT_IMAGE = "ohio_unemployment.png"


def read_data(filename):
    """Read dates and unemployment rates from a FRED CSV into two lists."""
    dates = []
    rates = []

    with open(filename, newline="") as f:
        reader = csv.reader(f)
        header_row = next(reader)

        # Use enumerate() to analyze the header row and find column positions
        date_index = 0
        rate_index = 1
        for index, column_header in enumerate(header_row):
            name = column_header.strip().lower()
            if "date" in name:
                date_index = index
            elif name == "ohur":
                rate_index = index

        for row in reader:
            try:
                current_date = datetime.strptime(row[date_index], "%Y-%m-%d")
                rate = float(row[rate_index])
            except (ValueError, IndexError):
                print(f"Skipping bad data row: {row}")
            else:
                dates.append(current_date)
                rates.append(rate)

    return dates, rates


def plot_data(dates, rates):
    """Create the time-series plot and save it to an image file."""
    try:
        plt.style.use("seaborn-v0_8-darkgrid")
    except OSError:
        plt.style.use("ggplot")

    fig = plt.figure(figsize=(10, 6))
    plt.plot(dates, rates, c="blue")

    plt.title("Ohio Unemployment (by Month): 1976 - 2022", fontsize=24)
    plt.xlabel("Date", fontsize=16)
    plt.ylabel("Unemp Rate", fontsize=16)
    plt.tick_params(axis="both", labelsize=14)

    plt.savefig(OUTPUT_IMAGE)
    plt.show()


def main():
    try:
        dates, rates = read_data(FILENAME)
    except FileNotFoundError:
        print(f"Error: could not find {FILENAME}.")
        return
    except Exception as err:
        print(f"Error reading {FILENAME}: {err}")
        return

    plot_data(dates, rates)


if __name__ == "__main__":
    main()