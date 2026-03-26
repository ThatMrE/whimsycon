from googleapiclient.discovery import build
from google.oauth2.credentials import Credentials
import json

token_path = r"C:\Users\ercre\.openclaw\workspace\gdrive_token.json"
with open(token_path) as f:
    token_data = json.load(f)

creds = Credentials(
    token=token_data['token'],
    refresh_token=token_data['refresh_token'],
    token_uri=token_data['token_uri'],
    client_id=token_data['client_id'],
    client_secret=token_data['client_secret'],
    scopes=token_data['scopes']
)

sheets_service = build('sheets', 'v4', credentials=creds)
drive_service = build('drive', 'v3', credentials=creds)

spreadsheet_id = '18X1awyYxTvqVi7pC7vslwqF6hZNwc5EGNkJM2M5t8CE'

# Get actual sheet ID
ss = sheets_service.spreadsheets().get(spreadsheetId=spreadsheet_id).execute()
sheet_id = ss['sheets'][0]['properties']['sheetId']
print(f"Actual sheet ID: {sheet_id}")

# Format header row
requests = [
    {
        'repeatCell': {
            'range': {
                'sheetId': sheet_id,
                'startRowIndex': 0,
                'endRowIndex': 1
            },
            'cell': {
                'userEnteredFormat': {
                    'backgroundColor': {'red': 0.18, 'green': 0.11, 'blue': 0.41},
                    'textFormat': {'bold': True, 'foregroundColor': {'red': 1, 'green': 1, 'blue': 1}, 'fontSize': 11},
                    'horizontalAlignment': 'CENTER'
                }
            },
            'fields': 'userEnteredFormat(backgroundColor,textFormat,horizontalAlignment)'
        }
    },
    {
        'updateSheetProperties': {
            'properties': {
                'sheetId': sheet_id,
                'gridProperties': {
                    'frozenRowCount': 1
                }
            },
            'fields': 'gridProperties.frozenRowCount'
        }
    }
]

sheets_service.spreadsheets().batchUpdate(
    spreadsheetId=spreadsheet_id,
    body={'requests': requests}
).execute()
print("Formatted header row")

# Share publicly viewable
drive_service.permissions().create(
    fileId=spreadsheet_id,
    body={'type': 'anyone', 'role': 'reader'},
    fields='id'
).execute()
print("Shared publicly")

sheet_url = f"https://docs.google.com/spreadsheets/d/{spreadsheet_id}"
print(f"Sheet URL: {sheet_url}")

with open(r"C:\Users\ercre\.openclaw\workspace\whimsycon\sheet_url.txt", 'w') as f:
    f.write(sheet_url)

print("Done!")
