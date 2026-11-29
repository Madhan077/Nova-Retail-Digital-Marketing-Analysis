# All Channels 
CANONICAL_CHANNELS = [
    "Facebook",
    "Google Ads",
    "Instagram",
    "YouTube",
    "Television",
    "Theatre"
]

# Types of Channels 
DIGITAL_CHANNELS = [
    "Facebook",
    "Google Ads",
    "Instagram",
    "YouTube"
]

OFFLINE_CHANNELS = [
    "Television",
    "Theatre"
] 

CHANNEL_TYPE = {
    "Facebook": "Digital",
    "Google Ads": "Digital",
    "Instagram":"Digital",
    "YouTube":"Digital",
    "Television":"Offline" ,
    "Theatre" : "Offline"
}



# known messy variants -> canonical name (matched after lowercasing + stripping)
CITY_ALIAS_MAP = {
    "mumbai": "Mumbai", "bombay": "Mumbai",
    "delhi": "Delhi", "new delhi": "Delhi",
    "bengaluru": "Bengaluru", "bangalore": "Bengaluru", "banglore": "Bengaluru",
    "kolkata": "Kolkata", "calcutta": "Kolkata",
    "chennai": "Chennai", "madras": "Chennai",
    "hyderabad": "Hyderabad",
    "pune": "Pune",
    "ahmedabad": "Ahmedabad",
    "jaipur": "Jaipur",
    "lucknow": "Lucknow",
    "chandigarh": "Chandigarh",
    "kochi": "Kochi",
    "indore": "Indore",
    "surat": "Surat",
    "nagpur": "Nagpur",
}

# canonical city -> (state, region, city_tier)
CANONICAL_CITIES = {
    "Mumbai": ("Maharashtra", "West", "Tier1"),
    "Delhi": ("Delhi", "North", "Tier1"),
    "Bengaluru": ("Karnataka", "South", "Tier1"),
    "Hyderabad": ("Telangana", "South", "Tier1"),
    "Chennai": ("Tamil Nadu", "South", "Tier1"),
    "Kolkata": ("West Bengal", "East", "Tier1"),
    "Pune": ("Maharashtra", "West", "Tier1"),
    "Ahmedabad": ("Gujarat", "West", "Tier2"),
    "Jaipur": ("Rajasthan", "North", "Tier2"),
    "Lucknow": ("Uttar Pradesh", "North", "Tier2"),
    "Chandigarh": ("Punjab", "North", "Tier2"),
    "Kochi": ("Kerala", "South", "Tier2"),
    "Indore": ("Madhya Pradesh", "Central", "Tier2"),
    "Surat": ("Gujarat", "West", "Tier2"),
    "Nagpur": ("Maharashtra", "West", "Tier3"),
}
