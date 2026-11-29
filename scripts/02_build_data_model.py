import pandas as pd
import os

from reference_data import*

#Directories
RAW_DIR ="../data/raw"                  #Location of Orginal/Raw CSV files
INTERIM_DIR = "../data/interim"         #Location where cleaned/intermediate files are saved
PROCESSED_DIR = "../data/processed"     #Location intended for final processed data

#Load All Digital Files
def load_digital_files():
    files = {
        "Facebook":'facebook_ads_raw.csv_clean.parquet',
        "Instagram":'instagram_ads_raw.csv_clean.parquet',
        "Google":'google_ads_raw.csv_clean.parquet',
        "Youtube":'youtube_ads_raw.csv_clean.parquet'
    }

    all_tables=[]

    for channel , file in files.items():
        file_path = os.path.join(INTERIM_DIR,file)
        df=pd.read_parquet(file_path)

        all_tables.append(df)

    return pd.concat(all_tables)


#Building Date Dimension Table
def build_date_dimension(df:pd.DataFrame)->pd.DataFrame:
    min_date = df['date'].min()
    max_date = df['date'].max()

    date_range = pd.date_range(min_date , max_date , freq='D')
    df_date = pd.DataFrame({'date':date_range})

    df_date['date_id'] = df_date['date'].dt.strftime('%Y%m%d').astype(int)
    df_date['day'] = df_date['date'].dt.day
    df_date['day_name'] = df_date['date'].dt.day_name()
    df_date['week_no'] = df_date['date'].dt.isocalendar().week.astype(int)
    df_date['month'] = df_date['date'].dt.month
    df_date['month_name'] = df_date['date'].dt.month_name()
    df_date['quarter'] = df_date['date'].dt.quarter
    df_date['year'] = df_date['date'].dt.year

    return df_date 

#Building Channel Dimension Table
def build_channel_dimension()->pd.DataFrame:
    rows = [ {'channel_id':index,'channel_name':channel,'type':CHANNEL_TYPE[channel]}
        for index,channel in enumerate(CANONICAL_CHANNELS,start=1)
    ]
    df_channel = pd.DataFrame(rows)

    return df_channel

#Building Geography Dimension Table
def build_geography_dimension()->pd.DataFrame:
    rows=[]
    geo_id =1

    for city ,( state,region,tier) in CANONICAL_CITIES.items():
        row = {
            'geo_id' : geo_id ,
            'city':city,
            'state':state,
            'region':region,
            'tier' : tier
        }
        rows.append(row)
        geo_id+=1

    df_geography = pd.DataFrame(rows)

    return df_geography

#Building Device Dimension Table
def build_device_dimension(df:pd.DataFrame)->pd.DataFrame:
    devices = df['device_type'].unique()
    rows=[]
    device_id = 1

    for device in devices:
        row = {
            'device_id' : device_id ,
            'device_name':device
        }
        rows.append(row)
        device_id+=1

    df_device=pd.DataFrame(rows)

    return df_device

#Building Campaign Dimension Table
def build_campaign_dimension(df:pd.DataFrame)->pd.DataFrame:
    df_campaign = df.groupby('campaign_id').agg(
        campaign_name = ('campaign_name','first'),
        objective = ('campaign_objective','first'),
        channel = ('channel','first'),
        start_date = ('date','min'),
        end_date = ('date','max')
    )

    return df_campaign

#Building Fact Table -  Ads
def build_ads_fact(df:pd.DataFrame,
                   dim_channel:pd.DataFrame,
                   dim_device:pd.DataFrame,
                   dim_geo:pd.DataFrame,
                   dim_campaign:pd.DataFrame)->pd.DataFrame :

    channel_map = dict(zip(dim_channel['channel_name'],dim_channel['channel_id']))
    device_map = dict(zip(dim_device['device_name'],dim_device['device_id']))
    geography_map = dict(zip(dim_geo['city'],dim_geo['geo_id']))

    df.dropna(inplace=True , subset=['date'])

    df_ads_fact = pd.DataFrame({
        'date_id':df['date'].dt.strftime("%Y%m%d").astype(int),
        'channel_id':df['channel'].map(channel_map),
        'campaign_id':df['campaign_id'],
        'geo_id':df['city'].map(geography_map),
        'device_id':df['device_type'].map(device_map),
        'impressions':df['impressions'],
        'clicks':df['clicks'],
        'video_views':df['video_views'],
        'spend_inr':df['spend_inr'],
        'leads':df['leads'],
        'ctr':df['ctr']
    })

    return df_ads_fact

#Building Fact Table - Leads 
def build_fact_leads(df:pd.DataFrame,
                     dim_channel:pd.DataFrame,
                     dim_device:pd.DataFrame,
                     dim_geo:pd.DataFrame)->pd.DataFrame:
    
    channel_map = dict(zip(dim_channel['channel_name'],dim_channel['channel_id']))
    device_map = dict(zip(dim_device['device_name'],dim_device['device_id']))
    geography_map = dict(zip(dim_geo['city'],dim_geo['geo_id']))

    df.dropna(inplace=True,subset=['date'])

    fact_leads = pd.DataFrame({
        'lead_id':df['lead_id'],
        'date_id':df['date'].dt.strftime("%Y%m%d").astype(int),
        'channel_id':df['source_channel'].map(channel_map),
        'campaign_id':df['campaign_id'],
        'geo_id':df['city'].map(geography_map),
        'device_id':df['device'].map(device_map),
        'lead_type':df['lead_type'],
        'converted_to_sale':df['converted_to_sale']
    })

    return fact_leads

#Building Fact Table - Sales
def build_fact_sales(df:pd.DataFrame,
                     dim_channel:pd.DataFrame,
                     dim_device:pd.DataFrame,
                     dim_geo:pd.DataFrame)->pd.DataFrame:
    
    channel_map = dict(zip(dim_channel['channel_name'],dim_channel['channel_id']))
    device_map = dict(zip(dim_device['device_name'],dim_device['device_id']))
    geography_map = dict(zip(dim_geo['city'],dim_geo['geo_id']))

    df.dropna(inplace=True,subset=['order_date'])

    fact_sales = pd.DataFrame({
        'order_id':df['order_id'],
        'date_id':df['order_date'].dt.strftime('%Y%m%d').astype(int),
        'channel_id':df['attributed_channel'].map(channel_map),
        'camapaign_id':df['attributed_campaign_id'],
        'product_category' : df['product_category'],
        'geo_id':df['city'].map(geography_map),
        'device_id':df['device'].map(device_map),
        'is_new_customer':df['is_new_customer'],
        'delivery_status':df['delivery_status'],
        'order_value_inr':df['order_value_inr'],
        'quantity':df['quantity'],
        'discount_pct':df['discount_pct']
    })

    return fact_sales
    

#Building Star Schema Model

def build_star_schema() :
    df = load_digital_files()

    print("****** Building Dimension Table ******")

    dim_date = build_date_dimension(df)
    dim_channel = build_channel_dimension()
    dim_geo = build_geography_dimension()
    dim_device = build_device_dimension(df)
    dim_campaign = build_campaign_dimension(df)

    #Save All Dimension Tables
    dim_date.to_parquet(os.path.join(PROCESSED_DIR,'dim_date.parquet'),index=False)
    dim_channel.to_parquet(os.path.join(PROCESSED_DIR,'dim_channel.parquet'),index=False)
    dim_geo.to_parquet(os.path.join(PROCESSED_DIR,'dim_geo.parquet'),index=False)
    dim_device.to_parquet(os.path.join(PROCESSED_DIR,'dim_device.parquet'),index=False)
    dim_campaign.to_parquet(os.path.join(PROCESSED_DIR,'dim_campaign.parquet'),index=False)

    print("******Buiulding Fact Table******")
    fact_ads = build_ads_fact(df,dim_channel,dim_device,dim_geo,dim_campaign)
    fact_ads.to_parquet(os.path.join(PROCESSED_DIR,'fact_ads.parquet'),index=False)

    df1 = pd.read_parquet(os.path.join(INTERIM_DIR,'leads_clean.parquet'))
    fact_leads = build_fact_leads(df1,dim_channel,dim_device,dim_geo)
    fact_leads.to_parquet(os.path.join(PROCESSED_DIR,'fact_leads.parquet'),index=False)

    df2 = pd.read_parquet(os.path.join(INTERIM_DIR,'sales_clean.parquet'))
    fact_sales = build_fact_sales(df2,dim_channel,dim_device,dim_geo)
    fact_sales.to_parquet(os.path.join(PROCESSED_DIR,'fact_sales.parquet'),index=False)

if __name__ == '__main__':
    build_star_schema()