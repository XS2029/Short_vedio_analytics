#!/usr/bin/env python3
import happybase

# 连接 HBase
connection = happybase.Connection('localhost')
table = connection.table('creator_dim')

# 生成 50 个创作者的模拟数据
for i in range(1, 51):
    creator_id = f'creator_{i}'
    # 随机生成粉丝数、视频数、平均观看时长
    follower_count = str(1000 + i * 200)
    video_count = str(10 + i % 50)
    avg_play_duration = str(30 + i % 200)
    
    # 插入数据
    table.put(creator_id, {
        b'info:follower_count': follower_count.encode(),
        b'info:video_count': video_count.encode(),
        b'info:avg_play_duration': avg_play_duration.encode()
    })
    print(f"Inserted {creator_id}")

print("All creators inserted successfully!")
