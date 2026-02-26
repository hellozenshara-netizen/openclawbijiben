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

def add_records(token, table_id, records):
    url = f"https://open.feishu.cn/open-apis/bitable/v1/apps/{app_token}/tables/{table_id}/records/batch_create"
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json; charset=utf-8"
    }
    payload = {"records": records}
    r = requests.post(url, json=payload, headers=headers)
    return r.json()

token = get_tenant_access_token()

# 1. 写入选品池
scout_records = [
    {
        "fields": {
            "产品名称": "n8n 获客黑工 (自动化脚本)",
            "核心痛点": "人工盯盘效率低，易漏潜在客户",
            "客单价": 199,
            "长尾关键词": "小红书获客;AI自动化;n8n实战",
            "审核状态": "待审核"
        }
    },
    {
        "fields": {
            "产品名称": "DeepSeek 万能指令库",
            "核心痛点": "写出来的文案像机器人，转化率低",
            "客单价": 29.9,
            "长尾关键词": "DeepSeek教程;文案神器;AI运营",
            "审核状态": "待审核"
        }
    }
]
print("Writing Scout records:", add_records(token, "tblexCZxVJFyueln", scout_records))

# 2. 写入内容工厂 (草稿)
creative_records = [
    {
        "fields": {
            "笔记标题": "被逼出来的自动化：我是如何用新版Agent每天低成本获取3条高意向线索的",
            "笔记正文/文案": "早。又是被债务或账单催醒的一天...（此处为早报中生成的文案摘要）",
            "发布状态": "待发布"
        }
    }
]
print("Writing Creative records:", add_records(token, "tblzv2pNmzDxVYxN", creative_records))
