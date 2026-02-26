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

def upload_drive_media(token, file_path):
    url = "https://open.feishu.cn/open-apis/drive/v1/medias/upload_all"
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
    return response.json().get("data", {}).get("file_token")

def update_creative_attachment(token, table_id, record_id, file_token):
    url = f"https://open.feishu.cn/open-apis/bitable/v1/apps/{app_token}/tables/{table_id}/records/{record_id}"
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json; charset=utf-8"
    }
    payload = {
        "fields": {
            "配图预览": [{"file_token": file_token}]
        }
    }
    r = requests.put(url, json=payload, headers=headers)
    return r.json()

token = get_tenant_access_token()
# 这个ID是内容工厂里那条重制版笔记的ID (通过之前的add_records返回获取, 假设是刚才最后一条)
# 实际操作中我会先检索一下该记录的ID
def get_last_record_id(token, table_id):
    url = f"https://open.feishu.cn/open-apis/bitable/v1/apps/{app_token}/tables/{table_id}/records"
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(url, headers=headers)
    items = r.json().get("data", {}).get("items", [])
    return items[-1].get("record_id") if items else None

table_id = "tblzv2pNmzDxVYxN"
record_id = get_last_record_id(token, table_id)
file_token = upload_drive_media(token, "xhs_viral_cover.png")

if record_id and file_token:
    res = update_creative_attachment(token, table_id, record_id, file_token)
    print("Upload Result:", res)
