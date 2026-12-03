import pandas as pd 

def load_price_munip():
    price_munip = pd.read_excel("../data/raw/price_municipalities.xlsx", skiprows=2)
    return price_munip

def load_pop_density():
    pop_density = pd.read_excel("../data/raw/pop_density.xlsx", sheet_name=["2015", "2016", "2017", "2018", "2019", "2020", "2021","2022","2023","2024"], skiprows=5)
    return pop_density

def load_pop_age_nat():
    pop_age_nat = pd.read_csv("../data/raw/pop_age_nat.csv")
    return pop_age_nat

def load_fiscal_income():
    fiscal_income = pd.read_excel("../data/raw/fiscal_income.xlsx")
    return fiscal_income

def load_ADI():
    ADI = pd.read_excel("../data/raw/ADI_municipalities.xlsx")
    return ADI
