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
import json
import random
import time
from datetime import datetime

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
    # 随机分配活跃度：20%高活，30%中活，30%低活，20%流失风险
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
    # 高活：更大概率产生互动和关注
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
        return random.randint(150, 300)   # 长观看
    elif level == 'medium':
        return random.randint(60, 180)
    elif level == 'low':
        return random.randint(20, 80)
    else:  # churn_risk
        return random.randint(5, 30)

def generate_log():
    user = random.choice(users)
    level = user_activity_level[user]
    action_probs = get_action_prob(level)
    action = random.choices(list(action_probs.keys()), weights=list(action_probs.values()))[0]
    
    video_id = random.choice(video_ids)
    creator_id = random.choice(creator_ids)
    content_type = random.choice(content_types)
    duration = get_duration(level) if action == 'play' else 0
    timestamp = int(time.time())
    dt = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    log = {
        "timestamp": timestamp,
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
    # 生成 50000 条日志，让数据更充分
    for _ in range(50000):
        print(generate_log())
        time.sleep(random.uniform(0.001, 0.02))  # 稍微加快生成速度
