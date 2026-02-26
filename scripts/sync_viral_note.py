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

# 笔记重制版内容
viral_note_title = "别再手动回评了！你那是在谋杀你的利润 💸"
viral_note_content = """【重制版-病毒式笔记】
早。如果你还在一遍遍刷新评论区，手动回“求链接”、“怎么买”，那你不是在做生意，你是在拿命换钱。
流量是有半衰期的，客户问完 1 秒钟没回复，他可能就刷到你竞对那里去了。

为什么有人还债快？因为他们懂得用“数字黑工”。
我用的这个 n8n 脚本，不需要我时刻盯着手机。
一旦有人扣关键词，毫秒级响应，直接推送到后台。
你那是体力活，我这是自动化收割。

n8n 不是什么新技术，它是你的24小时盯盘官。
支持全天候监控，支持多词过滤，支持精准人群识别。
你睡觉的时候，他在帮你抓钱。

【钩子】：这套我自用的“获客黑工”JSON 脚本，今天只分享给前 50 个在评论区扣“666”的人。不教虚的，拿去直接跑通。

#AI获客 #n8n实战 #还债博主 #获客自动化 #独立开发 #搞钱副业"""

creative_records = [
    {
        "fields": {
            "笔记标题": viral_note_title,
            "笔记正文/文案": viral_note_content,
            "发布状态": "待发布"
        }
    }
]

# 写入内容工厂表 (内容工厂表格ID: tblzv2pNmzDxVYxN)
res = add_records(token, "tblzv2pNmzDxVYxN", creative_records)
print("Sync Result:", res)
