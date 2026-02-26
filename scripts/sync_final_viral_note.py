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

# 笔记最终精品版内容
final_note_title = "同行在用 AI 悄悄收割，你还在靠体力活等死？"
final_note_content = """封面标题（冲击力）：
《同行在用 AI 悄悄收割，你还在靠体力活等死？》
（备选：辞退那个月薪 8k 的运营，我只用了 1 小时）

正文内容：
老板，醒醒吧。
你的同行睡着觉就把客获了，你还在盯着手机，手动回评论、搜关键词、私信打招呼？这种原始人的获客效率，活该你每天焦虑到失眠。你缺的不是销售，是能 24 小时替你卖命的“数字黑工”。

这就是我一直在用的 n8n 获客自动化黑工。这不是什么花哨的工具，这是对普通运营的降维打击：

1️⃣ 精准监控，全网截流：你手动搜关键词，AI 已经在毫秒级监控全网动态。只要竞品评论区出现“怎么买”、“求带”，AI 瞬间识别。
2️⃣ 自动化收割，非人工对比：人工回访叫“骚扰”，AI 结合业务逻辑的精准切入叫“顾问”。它不仅是回消息，是在帮你筛选出那个肯掏钱的人。
3️⃣ 零成本规模化：你雇 3 个人获客，我有 300 个 n8n 工作流在同时跑。你的天花板是体力上限，我的天花板是服务器带宽。

这世道，没人同情弱者。要么学会给 AI 递刀子，要么等着被 AI 割。

我把这套「n8n 自动化获客逻辑图」和「DeepSeek 精准截流话术」整理好了。

🔥 暴力钩子：
评论区扣“666”，我私发给你。
只给前 50 名，慢了别怪我也拉黑你。

#AI获客 #n8n实战 #还债博主 #获客自动化 #自动化营销 #生意经 #AI创业 #效率工具"""

creative_records = [
    {
        "fields": {
            "笔记标题": final_note_title,
            "笔记正文/文案": final_note_content,
            "发布状态": "待发布"
        }
    }
]

# 写入内容工厂表 (内容工厂表格ID: tblzv2pNmzDxVYxN)
res = add_records(token, "tblzv2pNmzDxVYxN", creative_records)
# Only print success to avoid encoding issues in log
if res.get("code") == 0:
    print("Success: Final viral note has been written to Bitable.")
else:
    print(f"Error: {res}")
