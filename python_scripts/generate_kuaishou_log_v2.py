import json
import random
import time
import sys
from datetime import datetime, timedelta

actions = ['play', 'like', 'comment', 'share', 'follow']
users = [f'user_{i}' for i in range(1, 1001)]          # 1000个用户
video_ids = [f'video_{i}' for i in range(1, 201)]      # 200个视频
creator_ids = [f'creator_{i}' for i in range(1, 51)]   # 50个创作者
content_types = ['comedy', 'drama', 'music', 'game', 'life']

# 为每个用户随机分配一个起始日期（过去 1~30 天）
user_start = {}
now = datetime.now()
for user in users:
    days_ago = random.randint(1, 30)
    start_dt = now - timedelta(days=days_ago)
    user_start[user] = int(start_dt.timestamp())

def generate_log():
    user = random.choice(users)
    # 时间戳 = 用户起始时间 + 0 到 (30天-1秒) 的随机偏移
    ts = user_start[user] + random.randint(0, 86400 * 30 - 1)
    dt = datetime.fromtimestamp(ts).strftime("%Y-%m-%d %H:%M:%S")
    action = random.choice(actions)
    video_id = random.choice(video_ids)
    creator_id = random.choice(creator_ids)
    content_type = random.choice(content_types)
    duration = random.randint(10, 300) if action == 'play' else 0
    log = {
        "timestamp": ts,
        "dt": dt,
        "user_id": user,
        "action": action,
        "video_id": video_id,
        "creator_id": creator_id,
        "content_type": content_type,
        "duration": duration
    }
    return json.dumps(log)

if __name__ == "__main__":
    total = 100000   # 可调整，如 100000 或 500000
    for i in range(total):
        print(generate_log())
        if i % 10000 == 0:
            print(f"已生成 {i} 条", file=sys.stderr)
        time.sleep(random.uniform(0.001, 0.01))
