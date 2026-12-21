import requests
import zipfile
import io
import os
import json

NETLIFY_TOKEN = "nfp_iQjZqHfC1vNYjoYzU1zn2RphKHHnAWGA7e1f"
SITE_NAME = "whimsyconsf"
WEBSITE_DIR = r"C:\Users\ercre\.openclaw\workspace\whimsycon\website"

headers = {
    "Authorization": f"Bearer {NETLIFY_TOKEN}",
    "Content-Type": "application/json"
}

# Step 1: Check if site exists, create or get it
print("Checking for existing site...")
sites_resp = requests.get("https://api.netlify.com/api/v1/sites", headers=headers)
sites = sites_resp.json()

site_id = None
site_url = None

if isinstance(sites, list):
    for site in sites:
        if site.get('name') == SITE_NAME:
            site_id = site['id']
            site_url = site.get('ssl_url') or site.get('url')
            print(f"Found existing site: {site_id} at {site_url}")
            break

if not site_id:
    print("Creating new site...")
    create_resp = requests.post(
        "https://api.netlify.com/api/v1/sites",
        headers=headers,
        json={"name": SITE_NAME}
    )
    print(f"Create response: {create_resp.status_code}")
    print(create_resp.text[:500])
    
    if create_resp.status_code in (200, 201):
        site_data = create_resp.json()
        site_id = site_data['id']
        site_url = site_data.get('ssl_url') or site_data.get('url')
        print(f"Created site: {site_id} at {site_url}")
    else:
        # Try to get the site by name again
        sites_resp2 = requests.get("https://api.netlify.com/api/v1/sites", headers=headers)
        for site in sites_resp2.json():
            if site.get('name') == SITE_NAME:
                site_id = site['id']
                site_url = site.get('ssl_url') or site.get('url')
                print(f"Found site after creation attempt: {site_id}")
                break

if not site_id:
    print("ERROR: Could not create or find site")
    exit(1)

# Step 2: Create zip of website files
print("\nZipping website files...")
zip_buffer = io.BytesIO()
with zipfile.ZipFile(zip_buffer, 'w', zipfile.ZIP_DEFLATED) as zf:
    for root, dirs, files in os.walk(WEBSITE_DIR):
        for file in files:
            file_path = os.path.join(root, file)
            arcname = os.path.relpath(file_path, WEBSITE_DIR)
            zf.write(file_path, arcname)
            print(f"  Added: {arcname}")

zip_data = zip_buffer.getvalue()
print(f"Zip size: {len(zip_data)} bytes")

# Step 3: Deploy
print("\nDeploying...")
deploy_headers = {
    "Authorization": f"Bearer {NETLIFY_TOKEN}",
    "Content-Type": "application/zip"
}

deploy_resp = requests.post(
    f"https://api.netlify.com/api/v1/sites/{site_id}/deploys",
    headers=deploy_headers,
    data=zip_data
)

print(f"Deploy response: {deploy_resp.status_code}")
if deploy_resp.status_code in (200, 201):
    deploy_data = deploy_resp.json()
    deploy_url = deploy_data.get('deploy_ssl_url') or deploy_data.get('deploy_url') or deploy_data.get('url')
    site_url = deploy_data.get('ssl_url') or f"https://{SITE_NAME}.netlify.app"
    if not site_url.endswith("/"):
        site_url += "/"
    print(f"Deploy URL: {deploy_url}")
    print(f"Site URL: {site_url}")
    
    # Save site URL
    with open(r"C:\Users\ercre\.openclaw\workspace\whimsycon\netlify_url.txt", 'w') as f:
        f.write(site_url)
    print(f"\nSaved site URL to netlify_url.txt")
else:
    print(f"Deploy error: {deploy_resp.text[:1000]}")
    # Still save expected URL
    expected_url = f"https://{SITE_NAME}.netlify.app/"
    with open(r"C:\Users\ercre\.openclaw\workspace\whimsycon\netlify_url.txt", 'w') as f:
        f.write(expected_url)

print("\nDone!")
