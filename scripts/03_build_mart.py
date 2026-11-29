import pandas as pd
import os 
import numpy as np

#Directories
PROCESSED_DIR = '../data/processed'
MART_DIR = '../data/processed/mart'

#Loading Star Schema
def load_star_schema():
    dimensions = ['dim_date','dim_channel','dim_device','dim_geo','dim_campaign']
    facts = ['fact_ads','fact_leads','fact_sales']

    star_schema={}

    for table in dimensions:
        star_schema[table] = pd.read_parquet(os.path.join(PROCESSED_DIR,f"{table}.parquet"))

    for table in facts:
        star_schema[table] = pd.read_parquet(os.path.join(PROCESSED_DIR,f"{table}.parquet"))

    return star_schema

FILTERS = ['date_id','channel_id','device_id','geo_id']

def saf_div(numerator,denominator):
    return np.where(denominator == 0 ,np.nan , numerator/denominator)

#Build Daily Ad Summary
def build_daily_ad_summary(star_schema):

     #Merge All Fact Tables
    fact_ads = star_schema['fact_ads']
    ads_summary = fact_ads.groupby(FILTERS,as_index=False).agg(
        impressions = ('impressions','sum'),
        clicks = ('clicks','sum'),
        video_views = ('video_views','sum'),
        spend_inr = ('spend_inr','sum'),
        leads = ('leads','sum')
    )

    fact_leads = star_schema['fact_leads']
    leads_summary = fact_leads.groupby(FILTERS,as_index = False).agg(
        lead_record = ('lead_id','count'),
        converted_leads = ('converted_to_sale','sum')
    )

    fact_sales = star_schema['fact_sales']
    sales_summary = fact_sales.groupby(FILTERS,as_index = False).agg(
        orders = ('order_id','count'),
        revenue = ('order_value_inr','sum'),
        new_customers = ('is_new_customer','sum')
        )

    mart = ads_summary.merge(leads_summary ,on=FILTERS,how ='outer').merge(sales_summary,on=FILTERS,how='outer')

    #Filling Missing Numerical Values
    numeric_cols = mart.columns.difference(FILTERS)
    mart[numeric_cols]=mart[numeric_cols].fillna(0)

    #Merging All Dimensions Tables
    mart = mart.merge(star_schema['dim_date'],on='date_id',how='left')
    mart = mart.merge(star_schema['dim_channel'],on='channel_id',how='left')
    mart = mart.merge(star_schema['dim_device'],on='device_id',how='left')
    mart = mart.merge(star_schema['dim_geo'],on = 'geo_id',how='left')

    #KPI Metrics 

    #1.Click Throug Rate(ctr)
    mart['ctr'] = saf_div(mart['clicks'],mart['impressions'])

    #2.Cost per Clicks(cpc)
    mart['cpc'] = saf_div(mart['spend_inr'],mart['clicks'])

    #3.Cost per Mile(cpm)
    mart['cpm'] = saf_div(mart['spend_inr'],mart['impressions'])*1000

    #4.Cost Per Leads(cpl)
    mart['cpl'] = saf_div(mart['spend_inr'],mart['leads'])

    #5.Customer Acqusition Cost(cac)
    mart['cac'] = saf_div(mart['spend_inr'],mart['new_customers'])

    #6.Return On Spend(ROAS)
    mart['roas'] = saf_div(mart['revenue'],mart['spend_inr'])

    return mart

#Pipeline - Build Marts
def building_marts():
    print('Load Star Schema')
    star_schema = load_star_schema()

    print('Build Marts')
    ads = build_daily_ad_summary(star_schema)
    ads.to_parquet(os.path.join(MART_DIR,'ads_mart.parquet'),index = False)

if __name__ == '__main__':
    building_marts()
