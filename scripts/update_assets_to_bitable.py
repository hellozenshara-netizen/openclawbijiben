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

def upload_image(token, file_path):
    url = "https://open.feishu.cn/open-apis/im/v1/images"
    form = {'image_type': 'message',
            'image': (open(file_path, 'rb'))}
    multi_form = MultipartEncoder(form)
    headers = {
        'Authorization': f'Bearer {token}',
        'Content-Type': multi_form.content_type
    }
    response = requests.post(url, headers=headers, data=multi_form)
    return response.json().get("data", {}).get("image_key")

def update_bitable_with_attachment(token, table_id, record_id, image_key, link):
    url = f"https://open.feishu.cn/open-apis/bitable/v1/apps/{app_token}/tables/{table_id}/records/{record_id}"
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json; charset=utf-8"
    }
    # Update Survey Link and Attachment
    payload = {
        "fields": {
            "调研链接/详情": {"url": link, "text": "点击查看"},
            "产品主图预览": [{"file_token": image_key}]
        }
    }
    r = requests.put(url, json=payload, headers=headers)
    return r.json()

token = get_tenant_access_token()

# Record IDs from previous run
n8n_record_id = "recvcjq0XKvsYW"
ds_record_id = "recvcjq0XKjgr9"

# Upload and Update
n8n_key = upload_image(token, "n8n_banner.png")
ds_key = upload_image(token, "deepseek_banner.png")

print("Updating n8n:", update_bitable_with_attachment(token, "tblexCZxVJFyueln", n8n_record_id, n8n_key, "https://n8n.io/workflows/7423-lead-generation-agent/"))
print("Updating DeepSeek:", update_bitable_with_attachment(token, "tblexCZxVJFyueln", ds_record_id, ds_key, "https://docs.together.ai/docs/prompting-deepseek-r1"))
