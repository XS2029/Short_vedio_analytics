import json
import random
import time
from datetime import datetime, timedelta

# 定义行为类型
actions = ['play', 'like', 'comment', 'share', 'follow']

# 用户数量
users = [f'user_{i}' for i in range(1, 1001)]

# 视频相关
video_ids = [f'video_{i}' for i in range(1, 201)]
creator_ids = [f'creator_{i}' for i in range(1, 51)]
content_types = ['comedy', 'drama', 'music', 'game', 'life']

# 为每个用户预先分配活跃度等级（影响行为概率和观看时长）
user_activity_level = {}
for user in users:
    r = random.random()
    if r < 0.2:
        level = 'high'
    elif r < 0.5:
        level = 'medium'
    elif r < 0.8:
        level = 'low'
    else:
        level = 'churn_risk'
    user_activity_level[user] = level

# 根据活跃度定义参数
def get_action_prob(level):
    if level == 'high':
        return {'play': 0.4, 'like': 0.2, 'comment': 0.1, 'share': 0.1, 'follow': 0.2}
    elif level == 'medium':
        return {'play': 0.5, 'like': 0.2, 'comment': 0.1, 'share': 0.05, 'follow': 0.15}
    elif level == 'low':
        return {'play': 0.7, 'like': 0.15, 'comment': 0.05, 'share': 0.05, 'follow': 0.05}
    else:  # churn_risk
        return {'play': 0.9, 'like': 0.05, 'comment': 0.02, 'share': 0.02, 'follow': 0.01}

def get_duration(level):
    if level == 'high':
        return random.randint(150, 300)
    elif level == 'medium':
        return random.randint(60, 180)
    elif level == 'low':
        return random.randint(20, 80)
    else:  # churn_risk
        return random.randint(5, 30)

# 设置时间范围：过去7天内
start_date = datetime.now() - timedelta(days=7)
end_date = datetime.now()

def get_random_timestamp():
    # 在7天内随机选择一个时间点
    delta_seconds = random.randint(0, 7 * 24 * 3600)
    dt = start_date + timedelta(seconds=delta_seconds)
    return int(dt.timestamp()), dt.strftime("%Y-%m-%d %H:%M:%S")

def generate_log():
    user = random.choice(users)
    level = user_activity_level[user]
    action_probs = get_action_prob(level)
    action = random.choices(list(action_probs.keys()), weights=list(action_probs.values()))[0]
    
    video_id = random.choice(video_ids)
    creator_id = random.choice(creator_ids)
    content_type = random.choice(content_types)
    duration = get_duration(level) if action == 'play' else 0
    timestamp, dt_str = get_random_timestamp()
    
    log = {
        "timestamp": timestamp,
        "dt": dt_str,
        "user_id": user,
        "action": action,
        "video_id": video_id,
        "creator_id": creator_id,
        "content_type": content_type,
        "duration": duration
    }
    return json.dumps(log)

if __name__ == "__main__":
    # 生成 50000 条日志
    for _ in range(50000):
        print(generate_log())
        time.sleep(random.uniform(0.001, 0.02))
