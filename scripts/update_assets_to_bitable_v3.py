import os
import requests
import json
from requests_toolbelt.multipart.encoder import MultipartEncoder

app_id = os.environ.get('FEISHU_APP_ID')
app_secret = os.environ.get('FEISHU_APP_SECRET')
app_token = 'QBSWbTICia2AGVsZqFGcxxifnPc'

def get_tenant_access_token():
    url = "https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal"
    payload = {"app_id": app_id, "app_secret": app_secret}
    r = requests.post(url, json=payload)
    return r.json().get("tenant_access_token")

def upload_bitable_media(token, file_path):
    url = f"https://open.feishu.cn/open-apis/bitable/v1/apps/{app_token}/media/upload"
    file_size = os.path.getsize(file_path)
    form = {
        'file_name': os.path.basename(file_path),
        'parent_type': 'bitable_file',
        'parent_node': app_token,
        'size': str(file_size),
        'file': (os.path.basename(file_path), open(file_path, 'rb'), 'application/octet-stream')
    }
    multi_form = MultipartEncoder(form)
    headers = {
        'Authorization': f'Bearer {token}',
        'Content-Type': multi_form.content_type
    }
    response = requests.post(url, headers=headers, data=multi_form)
    print(f"DEBUG Response: {response.text}")
    try:
        res_json = response.json()
        if res_json.get("code") == 0:
            return res_json.get("data", {}).get("file_token")
    except:
        pass
    return None

def update_bitable_with_attachment(token, table_id, record_id, file_token, link):
    url = f"https://open.feishu.cn/open-apis/bitable/v1/apps/{app_token}/tables/{table_id}/records/{record_id}"
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json; charset=utf-8"
    }
    payload = {
        "fields": {
            "调研链接/详情": {"url": link, "text": "点击查看"},
            "产品主图预览": [{"file_token": file_token}]
        }
    }
    r = requests.put(url, json=payload, headers=headers)
    return r.json()

token = get_tenant_access_token()
n8n_record_id = "recvcjq0XKvsYW"
ds_record_id = "recvcjq0XKjgr9"

n8n_token = upload_bitable_media(token, "n8n_banner.png")
ds_token = upload_bitable_media(token, "deepseek_banner.png")

if n8n_token:
    print("Updating n8n:", update_bitable_with_attachment(token, "tblexCZxVJFyueln", n8n_record_id, n8n_token, "https://n8n.io/workflows/7423-lead-generation-agent/"))
if ds_token:
    print("Updating DeepSeek:", update_bitable_with_attachment(token, "tblexCZxVJFyueln", ds_record_id, ds_token, "https://docs.together.ai/docs/prompting-deepseek-r1"))
