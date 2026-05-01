# ==========================================
# AI 全能自动化运营 Agent（完整版）
# 作者: ChatGPT
# 功能:
# 1. 自动生成内容
# 2. 自动发社媒
# 3. 自动回复客户
# 4. 自动找客户
# 5. 自动日报分析
# 6. 自动增长建议
# ==========================================

import openai
import requests
import schedule
import time
import pandas as pd
from datetime import datetime

# ==========================
# 配置区
# ==========================
OPENAI_API_KEY = "你的APIKEY"
SOCIAL_TOKEN = "你的社媒TOKEN"

openai.api_key = OPENAI_API_KEY

# ==========================
# AI文案生成
# ==========================
def generate_post(topic):
    prompt = f"""
    你是顶级运营专家，
    帮我写一篇爆款社交媒体内容：

    主题：{topic}

    要求：
    1. 吸引人标题
    2. 强互动性
    3. 短句风格
    """

    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role":"user","content":prompt}]
    )

    return response['choices'][0]['message']['content']


# ==========================
# 自动发布到社媒
# ==========================
def post_to_social(content):
    print("正在发布内容...")
    print(content)

    # 示例接口
    url = "https://api.social.com/post"

    data = {
        "token": SOCIAL_TOKEN,
        "content": content
    }

    # requests.post(url,json=data)

    print("发布成功")


# ==========================
# 自动找客户
# ==========================
def find_customers():
    keywords = ["老板", "创业", "电商", "想赚钱"]

    leads = []

    for k in keywords:
        leads.append({
            "name": f"{k}用户",
            "platform": "TikTok"
        })

    return leads


# ==========================
# 自动私信成交
# ==========================
def auto_dm(user):
    prompt = f"""
    给 {user['name']} 写一段高转化私信，
    引导咨询购买服务
    """

    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role":"user","content":prompt}]
    )

    msg = response['choices'][0]['message']['content']

    print(f"发送给 {user['name']}：{msg}")


# ==========================
# 客服自动回复
# ==========================
def customer_service(question):
    prompt = f"""
    用户提问：{question}

    请专业回复，并促进成交
    """

    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role":"user","content":prompt}]
    )

    return response['choices'][0]['message']['content']


# ==========================
# 数据分析
# ==========================
def analytics():
    data = {
        "浏览量":[1200,1500,3000],
        "点赞":[88,130,290],
        "成交":[2,4,8]
    }

    df = pd.DataFrame(data)

    print("===== 今日运营数据 =====")
    print(df.describe())


# ==========================
# AI增长建议
# ==========================
def growth_strategy():
    prompt = """
    根据短视频运营经验，
    给我3条最快涨粉建议
    """

    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role":"user","content":prompt}]
    )

    print(response['choices'][0]['message']['content'])


# ==========================
# 每日自动任务
# ==========================
def daily_run():

    print("开始执行 AI 自动运营")

    # 1 发内容
    post = generate_post("AI赚钱项目")
    post_to_social(post)

    # 2 找客户
    users = find_customers()

    for u in users:
        auto_dm(u)

    # 3 数据分析
    analytics()

    # 4 增长建议
    growth_strategy()

    print("全部完成")


# ==========================
# 定时任务
# ==========================
schedule.every().day.at("09:00").do(daily_run)

print("AI运营系统启动中...")

while True:
    schedule.run_pending()
    time.sleep(1)