# Vehicle Sales Analysis Dashboard

Interactive web application built with Python and Streamlit for exploratory analysis of vehicle sale listings in the United States (`vehicles.csv`).

## Features

- **Market overview metrics**: total listings, average price, average odometer reading, and average model year.
- **Manufacturer filter**: restricts the metrics, mileage histogram, and price-vs.-odometer scatter plot to one manufacturer.
- **Mileage histogram**: distribution of vehicle odometer readings.
- **Price vs. odometer scatter plot**: colored by vehicle condition.
- **Listings by manufacturer**: bar chart of listing counts grouped by manufacturer and vehicle type.
- **Raw data table**: optional view of the first 100 rows of the dataset.

## Visual analysis and key insights

### 1. Vehicle condition and sale price

![Price distribution by condition](assets/vehicles_price_vs_condition.png)

* **Hypothesis:** Vehicles in "like new" condition have a substantially higher median price and less variation than those categorized as "good" or "fair".
* **Conclusion:** The transition from "like new" to "excellent/good" produces the largest immediate percentage drop in median resale value. However, cars in "excellent" and "good" condition have overlapping price ranges, indicating that other factors (such as make and model) offset the vehicle's condition.

### 2. Depreciation by mileage and age

![Price depreciation by mileage](assets/vehicles_price_vs_odometer.png)

* **Hypothesis:** Value loss is steepest in the first years and tends to stabilize once the vehicle reaches high mileage.
* **Conclusion:** There is a strong negative correlation between mileage and price ($r < -0.6$). The depreciation curve is steepest up to **100,000 miles**; beyond that point, the rate of value loss decreases noticeably, approaching a floor in the secondary market.

### 3. Listing volume by category

![Listing volume by type](assets/vehicles_volume_by_type.png)

* **Key insight:** **SUV** and **sedan** categories account for the large majority of total listing volume on the platform, showing a strong market preference for these body styles.

## How to run

```bash
git clone https://github.com/derikpetiz/vehicles_env.git
cd vehicles_env
pip install -r requirements.txt
streamlit run app.py
```

Then open the local URL printed by Streamlit in your browser.

To run the tests:

```bash
pip install pytest
pytest -q
```

## Limitations

- This is an exploratory dashboard, not a price-prediction model; it does not estimate what a specific vehicle should sell for.
- The analysis is based on a static snapshot in `vehicles.csv`; listings, prices, and availability may have changed since the data was collected.
- Listing prices are asking prices and may differ from final transaction prices.
- The app reads the CSV as provided and does not clean outliers or impute missing values, so averages can be skewed by extreme or incomplete records.
- The manufacturer filter applies to the metrics, histogram, and scatter plot; the listings-by-manufacturer bar chart always shows the full dataset.
- Observed relationships (for example, between mileage and price) are correlations in this dataset and do not by themselves establish causation.

## Technologies

- Python 3
- Pandas
- Plotly Express
- Streamlit

## Online application

Access the published dashboard on Render: https://vehicles-env-8623.onrender.com/
