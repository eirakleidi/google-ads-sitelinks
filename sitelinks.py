from google.ads.googleads.client import GoogleAdsClient
import pandas as pd
import os

# === CONFIG ===
GOOGLE_ADS_YAML_PATH = "google-ads.yaml"
CSV_PATH = "SINGLE_ACCOUNT_MANY_SITELINKS.csv"
CUSTOMER_ID = "YOUR_CUSTOMER_ID"  

# === LIMITS ===
MAX_LINK_TEXT = 25
MAX_DESC1 = 35
MAX_DESC2 = 35

def truncate(text, max_len):
    return text if len(text) <= max_len else text[:max_len].rstrip()

def load_sitelinks(csv_path):
    df = pd.read_csv(csv_path)
    return df

def create_sitelink_asset(client, customer_id, link_text, desc1, desc2, final_url):
    asset_service = client.get_service("AssetService")
    asset_operation = client.get_type("AssetOperation")

    asset = asset_operation.create
    asset.final_urls.append(final_url)

    sitelink_asset = asset.sitelink_asset
    sitelink_asset.link_text = truncate(link_text, MAX_LINK_TEXT)
    sitelink_asset.description1 = truncate(desc1, MAX_DESC1)
    sitelink_asset.description2 = truncate(desc2, MAX_DESC2)

    response = asset_service.mutate_assets(
        customer_id=customer_id, operations=[asset_operation]
    )
    asset_resource = response.results[0].resource_name
    print(f" Created sitelink asset: {link_text} ({asset_resource})")
    return asset_resource

def main():
    # Load client
    client = GoogleAdsClient.load_from_storage(GOOGLE_ADS_YAML_PATH)
    
    # Load sitelinks from CSV
    df = load_sitelinks(CSV_PATH)

    for _, row in df.iterrows():
        link_text = row["Sitelink Text"]
        desc1 = row["Description Line 1"]
        desc2 = row["Description Line 2"]
        final_url = row["Final URL"]
        create_sitelink_asset(client, CUSTOMER_ID, link_text, desc1, desc2, final_url)

if __name__ == "__main__":
    main()
