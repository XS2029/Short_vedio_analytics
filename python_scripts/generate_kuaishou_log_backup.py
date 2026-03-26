import json
import random
import time
from datetime import datetime

# 定义行为类型（符合快手场景）
actions = ['play', 'like', 'comment', 'share', 'follow']

# 用户数量
users = [f'user_{i}' for i in range(1, 1001)]   # 1000个用户

# 视频相关
video_ids = [f'video_{i}' for i in range(1, 201)]          # 200个视频
creator_ids = [f'creator_{i}' for i in range(1, 51)]       # 50个创作者
content_types = ['comedy', 'drama', 'music', 'game', 'life']  # 内容类型

def generate_log():
    """生成一条日志"""
    # 随机选择一个视频
    video_id = random.choice(video_ids)
    # 随机选择一个创作者（与视频对应，这里简单随机）
    creator_id = random.choice(creator_ids)
    # 随机内容类型
    content_type = random.choice(content_types)
    # 随机观看时长（10-300秒）
    duration = random.randint(10, 300)
    # 随机行为
    action = random.choice(actions)
    # 当前时间戳
    timestamp = int(time.time())
    # 可选：格式化时间字符串（便于阅读）
    dt = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    log = {
        "timestamp": timestamp,
        "dt": dt,
        "user_id": random.choice(users),
        "action": action,
        "video_id": video_id,
        "creator_id": creator_id,
        "content_type": content_type,
        "duration": duration if action == 'play' else 0   # 只有播放行为才有观看时长
    }
    return json.dumps(log)

if __name__ == "__main__":
    # 生成10000条日志（可修改数量），输出到标准输出
    for _ in range(10000):
        print(generate_log())
        # 随机暂停0.01~0.1秒，模拟实时流
        time.sleep(random.uniform(0.01, 0.1))
