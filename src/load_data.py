import pandas as pd 
import geopandas as gpd

def load_price_municip():
    price_municip = pd.read_excel("../data/raw/price_municipalities.xlsx", skiprows=2)
    return price_municip

def load_pop_density():
    pop_density = pd.read_excel("../data/raw/pop_density.xlsx", sheet_name=["2015", "2016", "2017", "2018", "2019", "2020", "2021","2022","2023","2024"], skiprows=5)
    return pop_density

def load_pop_age_nat_gender_status():
    pop_age_nat_gender_status = pd.read_excel("../data/raw/pop_age_nat_gender_status.xlsx", sheet_name="Data as Table")
    return pop_age_nat_gender_status

def load_fiscal_income():
    fiscal_income = pd.read_excel("../data/raw/fiscal_income.xlsx")
    return fiscal_income

def load_ADI():
    ADI = pd.read_excel("../data/raw/ADI_municipalities.xlsx")
    return ADI

def  load_distance():
    distance = gpd.read_file("../data/raw/distance/distance.shp")
    return distance
