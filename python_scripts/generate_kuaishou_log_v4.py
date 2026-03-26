import json
import random
import sys
from datetime import datetime, timedelta

NUM_USERS = 1000
USER_TYPE_RATIOS = {
    "流失风险": 0.05,
    "低活": 0.20,
    "中活": 0.50,
    "高活": 0.25
}

actions = ['play', 'like', 'comment', 'share', 'follow']
video_ids = [f'video_{i}' for i in range(1, 201)]
creator_ids = [f'creator_{i}' for i in range(1, 51)]
content_types = ['comedy', 'drama', 'music', 'game', 'life']

def generate_user_data(user_type, user_id):
    # 确定活跃天数与行为数量
    if user_type == "流失风险":
        active_days = 1
        total_actions = random.randint(1, 5)
        max_watch_per_action = 50  # 确保总观看时长 < 100
    elif user_type == "低活":
        active_days = random.randint(1, 5)
        total_actions = random.randint(5, 20)
        max_watch_per_action = 200
    elif user_type == "中活":
        active_days = random.randint(10, 20)
        total_actions = random.randint(30, 60)
        max_watch_per_action = 300
    else:  # 高活
        active_days = random.randint(21, 30)
        total_actions = random.randint(70, 120)
        max_watch_per_action = 300

    logs = []
    # 活跃起始日期：今天往前推 active_days 天
    start_dt = datetime.now() - timedelta(days=active_days)
    start_ts = int(start_dt.timestamp())
    # 时间跨度（秒）
    span_seconds = active_days * 86400

    for _ in range(total_actions):
        # 随机时间戳
        ts = start_ts + random.randint(0, span_seconds - 1)
        dt = datetime.fromtimestamp(ts).strftime("%Y-%m-%d %H:%M:%S")
        action = random.choice(actions)
        video_id = random.choice(video_ids)
        creator_id = random.choice(creator_ids)
        content_type = random.choice(content_types)
        duration = 0
        if action == 'play':
            duration = random.randint(10, max_watch_per_action)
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
    # 计算每个类型的用户数量
    user_counts = {}
    remaining = NUM_USERS
    for utype, ratio in USER_TYPE_RATIOS.items():
        cnt = int(NUM_USERS * ratio)
        if cnt == 0 and ratio > 0:
            cnt = 1
        user_counts[utype] = cnt
        remaining -= cnt
    user_counts["中活"] += remaining

    all_logs = []
    user_counter = 1
    for utype, count in user_counts.items():
        for _ in range(count):
            user_id = f"user_{user_counter}"
            logs = generate_user_data(utype, user_id)
            all_logs.extend(logs)
            user_counter += 1

    random.shuffle(all_logs)
    for log in all_logs:
        print(json.dumps(log))

    # 打印统计信息
    print(f"Generated {len(all_logs)} logs for {NUM_USERS} users.", file=sys.stderr)
    print("User type counts:", user_counts, file=sys.stderr)

if __name__ == "__main__":
    main()
