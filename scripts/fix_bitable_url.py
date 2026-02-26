import os
import requests
import json

app_id = os.environ.get('FEISHU_APP_ID')
app_secret = os.environ.get('FEISHU_APP_SECRET')
app_token = 'QBSWbTICia2AGVsZqFGcxxifnPc'

def get_tenant_access_token():
    url = "https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal"
    payload = {"app_id": app_id, "app_secret": app_secret}
    r = requests.post(url, json=payload)
    return r.json().get("tenant_access_token")

def update_bitable_url_field(token, table_id, record_id, url_value):
    url = f"https://open.feishu.cn/open-apis/bitable/v1/apps/{app_token}/tables/{table_id}/records/{record_id}"
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json; charset=utf-8"
    }
    # For a URL (Hyperlink) type field in Bitable, the format is a dictionary with 'url' and optionally 'text'
    # If the field is a simple 'Text' field with URL validation, it might just need the string.
    # But usually, it's a Hyperlink field.
    payload = {
        "fields": {
            "调研链接/详情": url_value
        }
    }
    r = requests.put(url, json=payload, headers=headers)
    return r.json()

token = get_tenant_access_token()
n8n_record_id = "recvcjq0XKvsYW"
ds_record_id = "recvcjq0XKjgr9"

# Try updating with direct string first, or proper hyperlink object
res1 = update_bitable_url_field(token, "tblexCZxVJFyueln", n8n_record_id, "https://n8n.io/workflows/7423-lead-generation-agent/")
res2 = update_bitable_url_field(token, "tblexCZxVJFyueln", ds_record_id, "https://docs.together.ai/docs/prompting-deepseek-r1")

print("Update n8n result:", res1)
print("Update DeepSeek result:", res2)
