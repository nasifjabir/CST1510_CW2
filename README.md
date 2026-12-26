# COVID-19 Country Data App

A web app where users register, log in, and search, chart and edit COVID-19 figures by country. It is for anyone who wants to explore the data without writing code.

**Data:** COVID-19 totals by country, from the disease.sh API: https://disease.sh/v3/covid-19/countries

## Run it

```
python3 -m pip install -r requirements.txt
python3 fetch_data.py
python3 load_data.py
python3 -m streamlit run main.py
```

For the Ask AI page, copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and add your key.

## What is in it

| File | Job |
|---|---|
| `fetch_data.py` | gets the data from the API |
| `load_data.py` | copies it into the database |
| `main.py`, `pages/` | the Streamlit app |
| `app_model/` | database, users, data, login state, AI |

## Tests

```
python3 -m pytest
```
