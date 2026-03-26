import json
import random
import sys
from datetime import datetime, timedelta

# 用户总数
NUM_USERS = 1000
# 每个用户生成的行为数范围（最小、最大）
ACTIONS_PER_USER_MIN = 5
ACTIONS_PER_USER_MAX = 100

# 定义用户类型比例（总计100%）
# 流失风险用户：active_days <= 1，且总观看时长 < 100
# 低活用户：指标较低
# 中活用户：中等指标
# 高活用户：指标较高
USER_TYPE_RATIOS = {
    "流失风险": 0.05,   # 5%
    "低活": 0.20,       # 20%
    "中活": 0.50,       # 50%
    "高活": 0.25        # 25%
}

# 行为类型
actions = ['play', 'like', 'comment', 'share', 'follow']
video_ids = [f'video_{i}' for i in range(1, 201)]
creator_ids = [f'creator_{i}' for i in range(1, 51)]
content_types = ['comedy', 'drama', 'music', 'game', 'life']

def generate_user_data(user_type, user_id):
    """
    根据用户类型生成该用户的所有行为日志（列表）
    """
    # 确定活跃天数
    if user_type == "流失风险":
        active_days = 1
        total_actions = random.randint(1, 5)        # 极少行为
        max_watch_duration_per_action = 90          # 每次观看时长 < 100
    elif user_type == "低活":
        active_days = random.randint(1, 5)
        total_actions = random.randint(5, 20)
        max_watch_duration_per_action = 200
    elif user_type == "中活":
        active_days = random.randint(10, 20)
        total_actions = random.randint(30, 60)
        max_watch_duration_per_action = 300
    else:  # 高活
        active_days = random.randint(21, 30)
        total_actions = random.randint(70, 120)
        max_watch_duration_per_action = 300

    # 生成该用户的行为日志列表
    logs = []
    # 确定用户的活跃起始日期（过去 active_days 天内）
    start_dt = datetime.now() - timedelta(days=active_days)
    start_ts = int(start_dt.timestamp())
    # 时间跨度（秒）
    span_seconds = active_days * 86400

    for _ in range(total_actions):
        # 时间戳随机分布在活跃期内的某一天
        ts = start_ts + random.randint(0, span_seconds - 1)
        dt = datetime.fromtimestamp(ts).strftime("%Y-%m-%d %H:%M:%S")
        action = random.choice(actions)
        video_id = random.choice(video_ids)
        creator_id = random.choice(creator_ids)
        content_type = random.choice(content_types)
        duration = 0
        if action == 'play':
            # 观看时长控制在 max_watch_duration_per_action 以内
            duration = random.randint(10, max_watch_duration_per_action)
        log = {
            "timestamp": ts,
            "dt": dt,
            "user_id": user_id,
            "action": action,
            "video_id": video_id,
            "creator_id": creator_id,
            "content_type": content_type,
            "duration": duration
        }
        logs.append(log)
    return logs

def main():
    # 确定每个类型的用户数量
    user_counts = {}
    total_users = NUM_USERS
    remaining = total_users
    for utype, ratio in USER_TYPE_RATIOS.items():
        cnt = int(total_users * ratio)
        if cnt == 0 and ratio > 0:
            cnt = 1
        user_counts[utype] = cnt
        remaining -= cnt
    # 将剩余用户分配给最后一个类型（通常是中活）
    user_counts["中活"] += remaining

    # 生成所有用户日志
    all_logs = []
    user_id_counter = 1
    for utype, count in user_counts.items():
        for _ in range(count):
            user_id = f"user_{user_id_counter}"
            logs = generate_user_data(utype, user_id)
            all_logs.extend(logs)
            user_id_counter += 1

    # 打乱日志顺序，避免按用户集中
    random.shuffle(all_logs)

    # 输出 JSON（每行一个）
    for log in all_logs:
        print(json.dumps(log))

    # 输出统计信息到 stderr
    print(f"Generated {len(all_logs)} logs for {NUM_USERS} users.", file=sys.stderr)
    print("User type counts:", user_counts, file=sys.stderr)

if __name__ == "__main__":
    main()
