from google.ads.googleads.client import GoogleAdsClient
import pandas as pd
import re

# === CONFIG ===
GOOGLE_ADS_YAML_PATH = "google-ads.yaml"
CSV_PATH = "SINGLE_SITELINK_MANY_ACCOUNTS.csv"   # <-- your file
# === LIMITS ===
MAX_LINK_TEXT = 25
MAX_DESC1 = 35
MAX_DESC2 = 35

def truncate(text, max_len):
    text = "" if pd.isna(text) else str(text)
    return text if len(text) <= max_len else text[:max_len].rstrip()

def normalize_customer_id(value) -> str:
    # accepts 123-456-7890 or 1234567890
    s = "" if pd.isna(value) else str(value).strip()
    return re.sub(r"\D", "", s)

def load_sitelinks(csv_path):
    return pd.read_csv(csv_path, sep=None, engine="python", encoding="utf-8-sig")

def create_sitelink_asset(client, customer_id, link_text, desc1, desc2, final_url):
    asset_service = client.get_service("AssetService")
    asset_operation = client.get_type("AssetOperation")

    asset = asset_operation.create
    asset.final_urls.append(str(final_url).strip())

    sl = asset.sitelink_asset
    sl.link_text = truncate(link_text, MAX_LINK_TEXT)
    sl.description1 = truncate(desc1, MAX_DESC1)
    sl.description2 = truncate(desc2, MAX_DESC2)

    response = asset_service.mutate_assets(customer_id=customer_id, operations=[asset_operation])
    asset_resource = response.results[0].resource_name
    print(f" [{customer_id}] Created sitelink: '{sl.link_text}' -> {asset_resource}")
    return asset_resource

def attach_to_account(client, customer_id, asset_resource):
    customer_asset_service = client.get_service("CustomerAssetService")
    asset_field_type_enum = client.enums.AssetFieldTypeEnum

    op = client.get_type("CustomerAssetOperation")
    ca = op.create
    ca.asset = asset_resource
    ca.field_type = asset_field_type_enum.SITELINK

    resp = customer_asset_service.mutate_customer_assets(customer_id=customer_id, operations=[op])
    print(f" [{customer_id}] Linked at account level: {resp.results[0].resource_name}")

def main():
    client = GoogleAdsClient.load_from_storage(GOOGLE_ADS_YAML_PATH)
    df = load_sitelinks(CSV_PATH)

    # Your file's exact headers:
    required = ["Account/Customer ID", "Sitelink Text", "Description Line 1", "Description Line 2", "Final URL"]
    missing = [c for c in required if c not in df.columns]
    if missing:
        raise ValueError(f"Missing columns in CSV: {missing}. Found: {list(df.columns)}")

    for i, row in df.iterrows():
        customer_id = normalize_customer_id(row["Account/Customer ID"])
        if not customer_id:
            print(f" Row {i}: empty/invalid Account/Customer ID -> skipping")
            continue

        final_url = row["Final URL"]
        if pd.isna(final_url) or not str(final_url).strip():
            print(f" [{customer_id}] Row {i}: missing Final URL -> skipping")
            continue

        asset_res = create_sitelink_asset(
            client=client,
            customer_id=customer_id,
            link_text=row["Sitelink Text"],
            desc1=row["Description Line 1"],
            desc2=row["Description Line 2"],
            final_url=final_url,
        )
        attach_to_account(client, customer_id, asset_res)

if __name__ == "__main__":
    main()
