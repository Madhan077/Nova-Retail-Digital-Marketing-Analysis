import pandas as pd
#Hint : Pandas -> used for working with DataFrames and Series

import numpy as np
#Hint: Numpy -> numerical/data operations

from reference_data import *
#Hint: Import the reference data
#This Provides ref.CANONICAL_CHANNELS used below

#Normalize Channels
#Hint: "Normalize" = make different formats consistent

def normalize_channel(series:pd.Series):
    #Hint: This Function receives a Pandas Series Ex: df['channel']

    channel = series.astype(str).str.strip()    #astype(str) -> convert values to string
    #strip() -> remove spaces before/after the text Ex: " Instagram " -> "Instagram"
    
    channel = channel.str.lower()   #Converts Everything to Lowercase Ex: "Instagram" -> "instagram"

    lower_map ={channel.lower():channel for channel in CANONICAL_CHANNELS}
    #Create a dictionary that connects : lowercase name --> official name
    #Ex: "instagram" -> "Instagram"  , "facebook" -> "Facebook"

    normalized_channel = channel.map(lower_map).fillna(channel)
    #map() -> replace values using the dictionary
    #fillna() -> if no matching value is found , then keep the orginal value

    return normalized_channel
    #Send the cleaned channel column back

#Normalize Camapign Name
def get_mode(series:pd.Series):
    mode = series.mode()

    if not mode.empty:
        return mode.iloc[0]

    else:
        return series.iloc[0]


def normalize_campaign(df:pd.DataFrame):

    df=df.copy()
    df['campaign_name'] = df['campaign_name'].astype(str).str.strip().str.lower()
    #Convert campaign column to string -> remove spaces before/after -> convert to lowercase

    camp_mode=df.groupby('campaign_id')['campaign_name'].apply(get_mode)
    camp_mode_dict = camp_mode.to_dict()

    df['campaign_name'] = df['campaign_id'].map(camp_mode_dict)

    return df
    #Return the cleaned DataFrame

#Normalize City
def normalize_city(series:pd.Series):
    city = series.astype(str).str.strip().str.lower()
    #Convert campaign column to string -> remove spaces before/after -> convert to lowercase

    mapped_city = city.map(CITY_ALIAS_MAP).fillna(city)
    #map() -> replace values using the dictionary
    #fillna() -> if no matching value is found , then keep the orginal value

    return mapped_city

def city_lookup_info(series:pd.Series):

    state =[]
    region=[]
    tier=[]

    info = series.map(CANONICAL_CITIES)

    for city_info in info:

        if isinstance(city_info,tuple):
            state.append(city_info[0])
            region.append(city_info[1])
            tier.append(city_info[2])

        else:
            state.append(np.nan)
            region.append(np.nan)
            tier.append(np.nan)

    return state , region , tier 

#Fixing Numerical Columns

#Fix Spend INR Column
def fix_spend_inr(df:pd.DataFrame,feature:str):
    df[feature] = df[feature].str.replace("₹","").str.replace(",","")
    df[feature] = df[feature].astype('float64')
    df[feature] = df[feature].fillna(0)

    return df

def fix_negative_values(df:pd.DataFrame,feature:str):
    df[feature] = df[feature].abs()

    return df 

#Fix Date Features
def fix_date_feature(df:pd.DataFrame , feature:str):

    iso_format = "%Y-%m-%d %H:%M:%S"
    dash_format = "%d-%m-%Y"
    slash_format = "%d/%m/%Y"

    parsed_iso = pd.to_datetime(df[feature],format = iso_format , errors= 'coerce')
    parsed_dash = pd.to_datetime(df[feature],format = dash_format , errors='coerce')
    parsed_slash = pd.to_datetime(df[feature],format = slash_format,errors='coerce')

    left_overdates = df[feature].loc[
            df[feature].notna() & 
            parsed_iso.isna() &
            parsed_dash.isna() &
            parsed_slash.isna()
    ]

    idx = left_overdates.index 
    left_overdf = df.loc[idx]

    mdy_format = "%m/%d/%Y"
    parsed_mdy = pd.to_datetime(left_overdf[feature],format = mdy_format ,errors = 'coerce')

    new_date = pd.Series(pd.NaT,index = df.index,dtype = 'datetime64[ns]')

    new_date.loc[parsed_iso.notna()] = parsed_iso
    new_date.loc[parsed_dash.notna()] = parsed_dash
    new_date.loc[parsed_slash.notna()] = parsed_slash
    new_date.loc[idx] = parsed_mdy

    df[feature] = new_date

    return df




