import pandas as pd     #Used to read and manipulate CSV data
import os               #Used for handling ile/folder paths

from reference_data import *    #Import reference/standard data
from cleaning_utils import *    #Import normalize_channel() from the previous Python file

#Directories
RAW_DIR ="../data/raw/"                  #Location of Orginal/Raw CSV files
INTERIM_DIR = "../data/interim/"         #Location where cleaned/intermediate files are saved
PROCESSED_DIR = "../data/processed/"     #Location intended for final processed data

#Files
DIGITAL_FILES = {
    "Instagram":"instagram_ads_raw.csv",
    "Facebook": "facebook_ads_raw.csv",
    "Google Ads":"google_ads_raw.csv",      #Dictionary connecting: 
    "Youtube":"youtube_ads_raw.csv"         #channel_name : CSV file name
    
}
OFFLINE_FILES = {
    'Television':'television_ads_raw.csv',
    'Theatre':'theatre_ads_raw.csv'
}

def clean_digital(channel ,path):       #This function cleans ONE digital marketing file
                                        # channel = platform name
                                        # path = location of CSV file           

    df=pd.read_csv(path)                #Read CSV -> convert it into a Pandas DataFrame
        
    df['channel'] = normalize_channel(df['channel'])
                #Take the channel column -> send it to normalize_channel() -> get cleaned channel values
                #Put them back into df['channel']

    df = normalize_campaign(df)         #Take the DataFrame -> send it to normalize_campaign() -> get cleaned campaign values

    df['city']=normalize_city(df['city'])
    state , region , tier = city_lookup_info(df['city'])

    df['state'] = state
    df['region'] = region
    df['tier'] = tier

    df = fix_spend_inr(df , 'spend_inr') 
    df = fix_negative_values(df,'leads') 
    df = fix_date_feature(df , 'date') 

    return df       #Return the cleaned DataFrame

#Cleaning All Offline Channels
def clean_offline(channel,path):
    df=pd.read_csv(path)
    df['channel'] = normalize_channel(df['channel'])
    df = normalize_campaign(df)
    df['region_or_city'] = normalize_city(df['region_or_city'])
    state , region , tier = city_lookup_info(df['region_or_city'])

    df['state'] = state
    df['region'] = region
    df['tier'] = tier

    df  = fix_spend_inr(df , 'spend_inr')
    df = fix_negative_values(df , 'leads_attributed')
    df = fix_date_feature(df , 'date')

    return df

#Cleaning Leads 
def clean_leads(path):
    df= pd.read_csv(path)

    df['source_channel'] = normalize_channel(df['source_channel'])
    df = fix_date_feature(df ,'date')

    df['city'] = normalize_city(df['city'])
    state,region,tier = city_lookup_info(df['city'])

    df['state'] =state
    df['region'] = region
    df['tier'] = tier

    return df 

#Cleaning Sales
def clean_sales(path):
    df=pd.read_csv(path)

    df = fix_date_feature(df , 'order_date')
    df['attributed_channel'] = normalize_channel(df['attributed_channel'])
    df = fix_spend_inr(df,'order_value_inr')
    df = fix_negative_values(df , 'quantity')

    df['city'] = normalize_city(df['city'])
    state,region,tier = city_lookup_info(df['city'])
    
    df['state'] =state
    df['region'] = region
    df['tier'] = tier
    
    

    return df

#Main Data Cleaning and Transformation Pipeline
def clean_and_transform():      #This is the Main Function . It Controls the complete cleaning process

    for channel , fname in DIGITAL_FILES.items():   #Loop Through every channel/file in DIGITAL_FILES
                                                    #First Loop: channel = Facebook fname = facebook_ads_raw.csv
                                                    #Nex: Instagram , Google Ads , Youtube

        print(f"Cleaning:{channel}")    #Shows which file/channel is currently being processed

        file_path  = os.path.join(RAW_DIR,fname)    #Combine folder + filename
                                                    #Ex: ../data/raw + facebook_ads_raw.csv
                                                    #Result: ../data/raw/facebook_ads_raw.csv

        df = clean_digital(channel , file_path) #Calling the cleaning function

        out = os.path.join(INTERIM_DIR,f'{fname}_clean.parquet')
                                                    #Create the output path/name
                                                    #The Cleaned data will be stored inside the INTERIM folder

        df.to_parquet(out,index=False)
        #Save the cleaned DataFrame as Parquet file

    for channel , fname in OFFLINE_FILES.items():
        print(f"Cleaning:{channel}")
        file_path1 = os.path.join(RAW_DIR,fname)
        df= clean_offline(channel , file_path1)
        out=os.path.join(INTERIM_DIR,f'{fname}_clean.parquet')
        df.to_parquet(out , index=False)

    print("Cleaning:Leads")
    file_path = os.path.join(RAW_DIR,'leads_raw.csv')

    df=clean_leads(file_path)

    out = os.path.join(INTERIM_DIR,'leads_clean.parquet')
    df.to_parquet(out,index=False)

    print("Cleaning : Sales")
    file_path = os.path.join(RAW_DIR,'sales_orders_raw.csv')
    df=clean_sales(file_path)
    
    out = os.path.join(INTERIM_DIR,'sales_clean.parquet')
    df.to_parquet(out,index=False)

if __name__ == '__main__':      #Thsi Checks whether this file is being executed directly

    clean_and_transform()       #Start the Complete Cleaning Pipeline
